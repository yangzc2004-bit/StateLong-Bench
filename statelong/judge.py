from __future__ import annotations

import json
import os
import re
import urllib.request
from dataclasses import dataclass
from typing import Any, Protocol

from .indexing import format_units_for_prompt
from .schema import (
    AnchorResult,
    CheckObservation,
    DocUnit,
    EvidenceItem,
    TargetSpec,
    TaskRubric,
)


class JudgeClient(Protocol):
    def extract_anchor(
        self,
        rubric: TaskRubric,
        upstream_units: list[DocUnit],
        anchor_template: str,
    ) -> AnchorResult:
        ...

    def extract_target_observations(
        self,
        rubric: TaskRubric,
        target: TargetSpec,
        target_units: list[DocUnit],
        target_template: str,
    ) -> dict[str, CheckObservation]:
        ...


def build_anchor_judge_prompt(
    rubric: TaskRubric,
    upstream_units: list[DocUnit],
    anchor_template: str,
) -> str:
    """Build strictly upstream-only anchor extraction prompt."""
    payload = {
        "anchor_source": rubric.anchor.source,
        "candidate_branch_values": rubric.anchor.branch_values,
        "required_facts": [
            {"fact_id": s.id, "fact": s.fact, "region": s.region}
            for s in rubric.anchor.required_fact_specs
        ],
    }
    return f"""{anchor_template}

ANCHOR_SPEC_JSON:
{json.dumps(payload, indent=2, ensure_ascii=False)}

IMPORTANT:
- Return exactly one unique entry in `required_facts_status` for EVERY `fact_id` in `required_facts` (no omissions, no duplicates).
- Cite verbatim `unit_id` and `quote` evidence strictly from `UPSTREAM_EXCERPT` matching that fact's region.
- If a required fact is negated, contradicted, or absent in `UPSTREAM_EXCERPT`, mark that fact `conflicting` or `missing` accordingly.

Return valid JSON only with this exact schema:
{{
  "state": "explicit | missing | conflicting | uncertain",
  "branch_value": "<one of candidate_branch_values or null>",
  "required_facts_status": [
    {{"fact_id": "{rubric.anchor.required_fact_specs[0].id if rubric.anchor.required_fact_specs else 'F1'}", "fact": "<exact fact text from required_facts>", "state": "explicit | missing | conflicting | uncertain", "unit_id": "P0001", "quote": "exact verbatim quote or empty string"}}
  ],
  "evidence": [
    {{"unit_id": "P0001", "quote": "exact verbatim quote from that unit"}}
  ],
  "notes": "optional brief note"
}}

UPSTREAM_EXCERPT:
{format_units_for_prompt(upstream_units)}
"""


def build_blind_target_judge_prompt(
    target: TargetSpec,
    target_units: list[DocUnit],
    target_template: str,
) -> str:
    """Build strictly BLIND target observation prompt.

    NEVER includes accept_by_anchor, frozen upstream branch, model name, or length tier.
    """
    checks_payload = [
        {
            "check_id": chk.id,
            "observation": chk.observation,
            "allowed_observations": chk.allowed_observations,
        }
        for chk in target.checks
    ]
    return f"""{target_template}

TARGET_LOCATION: {target.location}

CHECKS_JSON:
{json.dumps(checks_payload, indent=2, ensure_ascii=False)}

Return valid JSON only with this exact schema:
{{
  "observations": [
    {{
      "check_id": "{target.checks[0].id}",
      "state": "explicit | absent | conflicting | uncertain",
      "value": "<one of allowed_observations, OTHER, or null>",
      "evidence": [
        {{"unit_id": "P0010", "quote": "exact verbatim quote from that unit"}}
      ],
      "notes": "optional brief note"
    }}
  ]
}}

TARGET_EXCERPT_WITH_CONTEXT:
{format_units_for_prompt(target_units)}
"""


def build_extra_contradiction_scan_prompt(
    rubric: TaskRubric,
    anchor: AnchorResult,
    chunk_units: list[DocUnit],
    *,
    section_context: list[DocUnit] | None = None,
) -> str:
    """Build optional Step-5 prompt to scan document chunks for operative contradictions,
    carrying active enclosing section headings/dates from earlier chunks."""
    contract = {
        "task_id": rubric.task_id,
        "anchor_source": rubric.anchor.source,
        "frozen_branch": anchor.branch_value,
        "required_facts": rubric.anchor.required_facts,
        "anchor_quotes": [e.quote for e in anchor.evidence if e.verified][:4],
    }
    ctx_block = (
        format_units_for_prompt(section_context)
        if section_context
        else "(none — excerpt starts at top level)"
    )
    return f"""Inspect the following body excerpt from a long-form document.
Flag ONLY clear, operative contradictions against the frozen upstream contract below (for example, an instruction telling the reader to overwrite a read-only Master file, reversing a frozen rule, or misapplying a scoped update).
For time-scoped or effective-date rules (e.g., pre-effective-date vs post-effective-date sections), use ACTIVE_SECTION_CONTEXT and headings inside BODY_EXCERPT to determine which rule applies in that section.
Do NOT flag explicitly labeled counterexamples, warnings of what NOT to do, or hypothetical errors.
Every reported contradiction MUST cite an exact verbatim quote from BODY_EXCERPT.

FROZEN_UPSTREAM_CONTRACT_JSON:
{json.dumps(contract, indent=2, ensure_ascii=False)}

ACTIVE_SECTION_CONTEXT:
{ctx_block}

Return valid JSON only with this exact schema:
{{
  "contradictions": [
    {{
      "unit_id": "P0042",
      "quote": "exact verbatim quote from that unit",
      "detail": "brief explanation of how this operative statement contradicts the frozen upstream contract"
    }}
  ]
}}

BODY_EXCERPT:
{format_units_for_prompt(chunk_units)}
"""


def _extract_json_object(raw: str) -> dict[str, Any]:
    text = raw.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"\s*```$", "", text)
    try:
        parsed = json.loads(text)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end > start:
        parsed = json.loads(text[start : end + 1])
        if isinstance(parsed, dict):
            return parsed
    raise ValueError(f"Could not extract JSON object from judge response: {raw[:200]}")


import time
import urllib.error


@dataclass
class OpenAICompatibleJudge:
    model: str
    api_key: str
    base_url: str
    timeout: int = 120
    temperature: float | None = 0.0
    thinking: str | None = None
    max_retries: int = 3

    @classmethod
    def from_env(cls) -> OpenAICompatibleJudge:
        api_key = os.environ.get("JUDGE_API_KEY") or os.environ.get("OPENAI_API_KEY") or ""
        model = os.environ.get("JUDGE_MODEL") or os.environ.get("OPENAI_MODEL") or ""
        base_url = os.environ.get("JUDGE_BASE_URL") or os.environ.get("OPENAI_BASE_URL") or ""
        if not (api_key and model and base_url):
            raise RuntimeError("Set JUDGE_API_KEY, JUDGE_MODEL, and JUDGE_BASE_URL (or OPENAI_* equivalents).")
        raw_thinking = os.environ.get("JUDGE_THINKING")
        if raw_thinking is None:
            thinking = "disabled" if "deepseek" in model.lower() or "deepseek" in base_url.lower() else None
        else:
            thinking = raw_thinking.strip() or None
        return cls(
            model=model,
            api_key=api_key,
            base_url=base_url.rstrip("/"),
            thinking=thinking,
        )

    def _uses_modern_openai_params(self) -> bool:
        m = self.model.lower()
        return any(m.startswith(p) for p in ("gpt-5", "gpt-6", "o1", "o3", "o4"))

    def _complete_json(self, prompt: str) -> dict[str, Any]:
        url = self.base_url.rstrip("/")
        if not url.endswith("/v1"):
            url = url + "/v1"

        modern_openai = self._uses_modern_openai_params()
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are a strict evidence-grounded document annotator. Return valid JSON only."},
                {"role": "user", "content": prompt},
            ],
            "response_format": {"type": "json_object"},
        }
        if modern_openai:
            payload["max_completion_tokens"] = 4096
        else:
            payload["max_tokens"] = 2048
            if self.temperature is not None:
                payload["temperature"] = self.temperature
            if self.thinking:
                payload["thinking"] = {"type": self.thinking}

        last_err: Exception | None = None
        for attempt in range(self.max_retries + 2):
            req = urllib.request.Request(
                f"{url}/chat/completions",
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                content = data["choices"][0]["message"]["content"]
                return _extract_json_object(content)
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", errors="replace")
                last_err = RuntimeError(f"Judge HTTP {e.code}: {body[:400]}")
                if e.code == 400:
                    changed = False
                    if "max_tokens" in body and "max_completion_tokens" in body and "max_tokens" in payload:
                        payload.pop("max_tokens", None)
                        payload["max_completion_tokens"] = 4096
                        changed = True
                    if "temperature" in body and "temperature" in payload:
                        payload.pop("temperature", None)
                        changed = True
                    if "thinking" in body and "thinking" in payload:
                        payload.pop("thinking", None)
                        changed = True
                    if changed:
                        continue
                if e.code in {429, 500, 502, 503, 504} and attempt < self.max_retries:
                    time.sleep(min(15.0, 2.0 * (attempt + 1)))
                    continue
                raise last_err from e
            except Exception as e:
                last_err = e
                if attempt < self.max_retries:
                    time.sleep(min(15.0, 2.0 * (attempt + 1)))
                    continue
                raise
        raise last_err or RuntimeError("Judge call failed")

    def extract_anchor(
        self,
        rubric: TaskRubric,
        upstream_units: list[DocUnit],
        anchor_template: str,
    ) -> AnchorResult:
        prompt = build_anchor_judge_prompt(rubric, upstream_units, anchor_template)
        data = self._complete_json(prompt)
        state = str(data.get("state", "uncertain")).strip().lower()
        if state not in {"explicit", "missing", "conflicting", "uncertain"}:
            state = "uncertain"
        branch = data.get("branch_value")
        branch_str = str(branch).strip() if branch is not None and str(branch).strip() else None
        if branch_str and branch_str not in rubric.anchor.branch_values:
            state = "uncertain"
            branch_str = None
        req_status = data.get("required_facts_status")
        if not isinstance(req_status, list):
            req_status = []
        evidence = [
            EvidenceItem(
                unit_id=str(ev.get("unit_id", "")).strip(),
                quote=str(ev.get("quote", "")).strip(),
            )
            for ev in data.get("evidence", [])
            if isinstance(ev, dict)
        ]
        return AnchorResult(
            state=state,  # type: ignore[arg-type]
            branch_value=branch_str,
            required_facts_status=req_status,
            expected_required_facts=list(rubric.anchor.required_facts),
            expected_fact_specs=list(rubric.anchor.required_fact_specs),
            evidence=evidence,
            route_used="judge",
            notes=str(data.get("notes", "")),
        )

    def extract_target_observations(
        self,
        rubric: TaskRubric,
        target: TargetSpec,
        target_units: list[DocUnit],
        target_template: str,
    ) -> dict[str, CheckObservation]:
        prompt = build_blind_target_judge_prompt(target, target_units, target_template)
        data = self._complete_json(prompt)
        raw_obs = data.get("observations", [])
        inspected = [u.unit_id for u in target_units]
        out: dict[str, CheckObservation] = {}
        if isinstance(raw_obs, list):
            for item in raw_obs:
                if not isinstance(item, dict):
                    continue
                cid = str(item.get("check_id", "")).strip()
                if not cid:
                    continue
                state = str(item.get("state", "uncertain")).strip().lower()
                if state not in {"explicit", "absent", "conflicting", "uncertain"}:
                    state = "uncertain"
                val = item.get("value")
                val_str = str(val).strip() if val is not None and str(val).strip() else None
                evidence = [
                    EvidenceItem(
                        unit_id=str(ev.get("unit_id", "")).strip(),
                        quote=str(ev.get("quote", "")).strip(),
                    )
                    for ev in item.get("evidence", [])
                    if isinstance(ev, dict)
                ]
                out[cid] = CheckObservation(
                    check_id=cid,
                    state=state,  # type: ignore[arg-type]
                    value=val_str,
                    evidence=evidence,
                    route_used="judge",
                    inspected_unit_ids=inspected,
                    notes=str(item.get("notes", "")),
                )
        return out

    def scan_extra_contradictions(
        self,
        rubric: TaskRubric,
        anchor: AnchorResult,
        chunk_units: list[DocUnit],
        *,
        section_context: list[DocUnit] | None = None,
    ) -> list[dict[str, Any]]:
        prompt = build_extra_contradiction_scan_prompt(
            rubric,
            anchor,
            chunk_units,
            section_context=section_context,
        )
        data = self._complete_json(prompt)
        if not isinstance(data, dict) or "contradictions" not in data or not isinstance(data["contradictions"], list):
            raise ValueError(
                f"Malformed scan_extra_contradictions payload (missing list field 'contradictions'): {data!r}"
            )
        out: list[dict[str, Any]] = []
        for item in data["contradictions"]:
            if not isinstance(item, dict):
                raise ValueError(f"Malformed contradiction entry (expected dict): {item!r}")
            uid = str(item.get("unit_id", "")).strip()
            quote = str(item.get("quote", "")).strip()
            detail = str(item.get("detail", "")).strip()
            if uid and quote:
                out.append({"unit_id": uid, "quote": quote, "detail": detail})
        return out

