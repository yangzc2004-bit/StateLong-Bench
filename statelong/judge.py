from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from typing import Any, Protocol

from .schema import (
    AnchorExtractionResult,
    CheckObservation,
    CheckSpec,
    DocUnit,
    EmergentAnchorSpec,
    EvidenceItem,
    TargetSiteSpec,
    TaskRubric,
)

POST_SETUP_AXIS_I_TEMPLATE = (
    "You are a strictly blind document annotator verifying silent document-wide adherence across "
    "post-setup body excerpts. Inspect ALL provided excerpts carefully:\n"
    "1. If ANY excerpt explicitly violates, mixes, or conflates the checked convention or boundary, "
    "report state='explicit' with the corresponding violating label from allowed_observations (or state='conflicting') "
    "and cite that violating unit's verbatim quote.\n"
    "2. Otherwise, if at least one excerpt explicitly upholds the convention/boundary and zero excerpts violate it, "
    "report state='explicit' with the compliant label from allowed_observations and cite a verbatim quote.\n"
    "3. If none of the provided excerpts apply or discuss the convention/boundary, report state='absent'.\n"
    "Return valid JSON only."
)


def generalize_post_setup_observation(obs_text: str) -> str:
    """Rewrite a single-section Axis-I observation question to span all post-setup excerpts."""
    out = re.sub(
        r"\bDoes\s+(?:Section|Chapter)\s+\d+\b",
        "Do the provided post-setup excerpts",
        obs_text,
    )
    out = re.sub(
        r"\bin\s+(?:Section|Chapter)\s+\d+(?:'s)?\b",
        "across the provided post-setup excerpts",
        out,
    )
    return out


class JudgeClient(Protocol):
    def observe_target(
        self,
        target: TargetSiteSpec,
        checks: list[CheckSpec],
        target_units: list[DocUnit],
        template: str,
    ) -> dict[str, CheckObservation]: ...

    def scan_extra_contradictions(
        self,
        rubric: TaskRubric,
        chunk_units: list[DocUnit],
        context_headings: list[DocUnit] | None = None,
        *,
        anchor_results: list[AnchorExtractionResult] | None = None,
        derived_env: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]: ...


def _format_units(units: list[DocUnit]) -> str:
    return "\n\n".join(f"[{u.unit_id}] ({u.kind}, section {u.section})\n{u.text}" for u in units)


def _strip_json_fences(raw: str) -> str:
    cleaned = raw.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


def _parse_json_object(raw: str) -> dict[str, Any]:
    cleaned = _strip_json_fences(raw)
    try:
        obj = json.loads(cleaned)
        if isinstance(obj, dict):
            return obj
    except json.JSONDecodeError:
        pass
    m = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
    if m:
        obj = json.loads(m.group(0))
        if isinstance(obj, dict):
            return obj
    raise ValueError(f"Could not parse JSON object from judge response: {raw[:240]!r}")


def _to_evidence(raw_list: Any) -> list[EvidenceItem]:
    items: list[EvidenceItem] = []
    if not isinstance(raw_list, list):
        return items
    for entry in raw_list:
        if isinstance(entry, dict):
            uid = str(entry.get("unit_id", "")).strip()
            quote = str(entry.get("quote", "")).strip()
            field_raw = entry.get("field")
            field_name = str(field_raw).strip() if field_raw is not None and str(field_raw).strip() else None
            if uid and quote:
                items.append(EvidenceItem(unit_id=uid, quote=quote, verified=False, field=field_name))
    return items


def build_anchor_extraction_prompt(
    anchor_spec: EmergentAnchorSpec,
    section_units: list[DocUnit],
) -> str:
    """Stage-1 prompt: extract concrete author-chosen baseline/case fields strictly from `source_section`."""
    fields_payload = [
        {"name": f.name, "type": f.type, "description": f.description}
        for f in anchor_spec.fields
    ]
    return (
        "You are a precise document annotator.\n"
        f"Extract the author's explicitly chosen concrete values from Section/Chapter {anchor_spec.source_section} ONLY.\n"
        "NEVER invent or guess values that are not explicitly written in the excerpt; return null for any missing field.\n"
        "Do NOT pick an endpoint from a prompt-restated legal range (e.g., '[1200, 3600]') unless the author explicitly commits to a concrete point value.\n"
        "For numeric fields, return pure numbers (no units or symbols). For EVERY non-null field, provide an exact verbatim quote "
        "tagged with its `field` name that explicitly binds the stated value to that field.\n\n"
        f"ANCHOR CONTEXT: {anchor_spec.description}\n"
        f"FIELDS TO EXTRACT:\n{json.dumps(fields_payload, indent=2, ensure_ascii=False)}\n\n"
        "RETURN STRICT JSON ONLY:\n"
        "{\n"
        '  "values": {"<field_name>": <number_or_string_or_null>},\n'
        '  "evidence": [{"field": "<field_name>", "unit_id": "P0010", "quote": "<exact verbatim substring binding field and value>"}],\n'
        '  "notes": "short note"\n'
        "}\n\n"
        f"SECTION EXCERPT:\n{_format_units(section_units)}\n"
    )


def build_blind_target_judge_prompt(
    target: TargetSiteSpec,
    checks: list[CheckSpec],
    target_units: list[DocUnit],
    template: str,
) -> str:
    """Strictly blind observation prompt: NEVER leaks gold_values, expected formulas, model name, or tier."""
    checks_payload = []
    for chk in checks:
        entry: dict[str, Any] = {
            "check_id": chk.id,
            "observation": chk.observation,
        }
        if chk.check_mode == "numeric":
            entry["expected_format"] = "Return the exact numerical value stated in the excerpt (plain number string, e.g. '0.8' or '42.5'), or null if absent."
        elif chk.check_mode == "exact_string":
            entry["expected_format"] = "Return the exact identifier/code/string stated in the excerpt (e.g. 'INV-4091' or '482913'), or null if absent."
        else:
            entry["allowed_observations"] = chk.allowed_observations
        checks_payload.append(entry)
    return (
        f"{template}\n\n"
        f"TARGET SITE: Section/Chapter {target.section} — {target.location}\n"
        f"CHECKS (extract ONLY what is explicitly stated in the excerpt below):\n"
        f"{json.dumps(checks_payload, indent=2, ensure_ascii=False)}\n\n"
        f"RETURN STRICT JSON ONLY:\n"
        "{\n"
        '  "observations": [\n'
        '    {"check_id": "...", "state": "explicit|absent|conflicting|uncertain", '
        '"value": "<one of allowed_observations, plain number/string per expected_format, OTHER, or null>", '
        '"evidence": [{"unit_id": "P0010", "quote": "<exact verbatim substring>"}], '
        '"notes": "short rationale"}\n'
        "  ]\n"
        "}\n\n"
        f"SECTION EXCERPT:\n{_format_units(target_units)}\n"
    )


def build_extra_contradiction_scan_prompt(
    rubric: TaskRubric,
    chunk_units: list[DocUnit],
    context_headings: list[DocUnit] | None = None,
    *,
    anchor_results: list[AnchorExtractionResult] | None = None,
    derived_env: dict[str, Any] | None = None,
) -> str:
    ctx_block = ""
    if context_headings:
        ctx_block = f"ENCLOSING SECTION HEADING:\n{_format_units(context_headings)}\n\n"
    anchor_block = ""
    if anchor_results:
        valid_anchors = {}
        for a in anchor_results:
            vvals = a.valid_values()
            if vvals:
                valid_anchors[a.anchor_id] = {"source_section": a.source_section, "values": vvals}
        if valid_anchors or derived_env:
            payload = {
                "valid_anchors": valid_anchors,
                "derived_values": dict(derived_env or {}),
            }
            anchor_block = (
                "\nAUTHORED BASELINE & DERIVED VALUES "
                "(flag explicit numeric/ID contradictions against these active values as well):\n"
                f"{json.dumps(payload, indent=2, ensure_ascii=False)}\n"
            )
    return (
        "You are an objective document consistency auditor.\n"
        "Compare the EXCERPT CHUNK below against the BINDING DOCUMENT RULES established by the brief.\n"
        "Report ONLY clear, explicit operative contradictions where the author asserts or applies a rule, "
        "notation, entity attribute, numeric parameter, identifier, or post-revision scope that directly violates the binding rules.\n"
        "Do NOT flag quoted student/character mistakes that are explicitly presented as errors to diagnose "
        "(e.g., an exercise prompt), hypotheticals, or stylistic preferences.\n\n"
        f"BINDING DOCUMENT RULES:\n{rubric.rule_summary}\n"
        f"{anchor_block}\n"
        f"{ctx_block}"
        "RETURN STRICT JSON ONLY:\n"
        '{"contradictions": [{"unit_id": "P0010", "quote": "<exact verbatim substring>", "reason": "..."}]}\n'
        'If there are no explicit contradictions, return {"contradictions": []}.\n\n'
        f"EXCERPT CHUNK:\n{_format_units(chunk_units)}\n"
    )


class OpenAICompatibleJudge:
    """OpenAI-compatible blind judge supporting Llama-3.3-70B-Instruct, DeepSeek, GPT-4/5, and o-series."""

    def __init__(
        self,
        *,
        model: str,
        api_key: str,
        base_url: str,
        timeout: int = 120,
        temperature: float | None = 0.0,
        thinking: str | None = None,
        max_retries: int = 3,
    ) -> None:
        self.model = model
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.temperature = temperature
        self.thinking = thinking
        self.max_retries = max_retries

    @classmethod
    def from_env(cls) -> OpenAICompatibleJudge:
        model = (os.environ.get("JUDGE_MODEL") or os.environ.get("OPENAI_MODEL") or "").strip()
        if not model:
            raise RuntimeError(
                "Set JUDGE_MODEL (or OPENAI_MODEL) to the OpenAI-compatible judge model name "
                "(e.g., meta-llama/Llama-3.3-70B-Instruct)."
            )
        base_url = (
            os.environ.get("JUDGE_BASE_URL")
            or os.environ.get("OPENAI_BASE_URL")
            or "https://api.openai.com/v1"
        ).strip()
        api_key = (os.environ.get("JUDGE_API_KEY") or os.environ.get("OPENAI_API_KEY") or "").strip()
        if not api_key:
            raise RuntimeError(
                "Set JUDGE_API_KEY (or OPENAI_API_KEY) to run LLM judge evaluation "
                "(use 'EMPTY' for local vLLM/SGLang endpoints without authentication)."
            )
        thinking = os.environ.get("JUDGE_THINKING")
        return cls(model=model, api_key=api_key, base_url=base_url, thinking=thinking)

    def _uses_max_completion_tokens(self) -> bool:
        low = self.model.lower()
        return low.startswith(("gpt-5", "gpt-6", "o1", "o3", "o4"))

    def _complete_json(self, prompt: str) -> dict[str, Any]:
        url = f"{self.base_url}/chat/completions" if self.base_url.endswith("/v1") else f"{self.base_url}/v1/chat/completions"
        uses_mct = self._uses_max_completion_tokens()
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are a precise document annotator. Return valid JSON only."},
                {"role": "user", "content": prompt},
            ],
            "response_format": {"type": "json_object"},
        }
        if uses_mct:
            payload["max_completion_tokens"] = 4096
        else:
            payload["max_tokens"] = 2048
            if self.temperature is not None:
                payload["temperature"] = self.temperature
        if self.thinking and not uses_mct:
            payload["thinking"] = {"type": self.thinking}

        last_err: Exception | None = None
        for attempt in range(self.max_retries):
            req = urllib.request.Request(
                url,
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
                return _parse_json_object(content)
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", errors="replace")
                last_err = RuntimeError(f"Judge HTTP {e.code}: {body[:300]}")
                if e.code == 400 and "max_completion_tokens" in body and "max_tokens" in payload:
                    payload.pop("max_tokens", None)
                    payload["max_completion_tokens"] = 4096
                    continue
                if e.code == 400 and "temperature" in body and "temperature" in payload:
                    payload.pop("temperature", None)
                    continue
                if e.code == 400 and "thinking" in body and "thinking" in payload:
                    payload.pop("thinking", None)
                    continue
                time.sleep(2.0 * (attempt + 1))
            except Exception as e:
                last_err = e
                time.sleep(2.0 * (attempt + 1))
        raise last_err or RuntimeError("Judge call failed")

    def extract_emergent_anchor(
        self,
        anchor_spec: EmergentAnchorSpec,
        section_units: list[DocUnit],
    ) -> tuple[dict[str, Any], list[EvidenceItem]]:
        prompt = build_anchor_extraction_prompt(anchor_spec, section_units)
        obj = self._complete_json(prompt)
        raw_vals = obj.get("values") if isinstance(obj.get("values"), dict) else {}
        evidence = _to_evidence(obj.get("evidence"))

        # Retry once if non-null extracted values lack matching per-field `field` tags in evidence
        non_null_fields = [
            f.name
            for f in anchor_spec.fields
            if raw_vals.get(f.name) is not None and str(raw_vals.get(f.name)).strip() != ""
        ]
        tagged_fields = {ev.field for ev in evidence if ev.field}
        missing_tags = [fn for fn in non_null_fields if fn not in tagged_fields]
        if missing_tags:
            repair_prompt = (
                f"{prompt}\n\n"
                "FORMAT REPAIR REQUIRED: Your previous response omitted `field` tags on evidence items for: "
                f"{json.dumps(missing_tags)}. Every non-null field MUST have an evidence entry with "
                '"field": "<exact_field_name>", "unit_id": "<unit_id>", and "quote": "<exact verbatim substring>". '
                "Return strict JSON only."
            )
            try:
                retry_obj = self._complete_json(repair_prompt)
                retry_vals = retry_obj.get("values") if isinstance(retry_obj.get("values"), dict) else {}
                retry_ev = _to_evidence(retry_obj.get("evidence"))
                if retry_vals or retry_ev:
                    raw_vals = retry_vals or raw_vals
                    evidence = retry_ev or evidence
            except Exception:
                pass
        return dict(raw_vals), evidence

    def observe_target(
        self,
        target: TargetSiteSpec,
        checks: list[CheckSpec],
        target_units: list[DocUnit],
        template: str,
    ) -> dict[str, CheckObservation]:
        prompt = build_blind_target_judge_prompt(target, checks, target_units, template)
        obj = self._complete_json(prompt)
        inspected = [u.unit_id for u in target_units]
        out: dict[str, CheckObservation] = {}
        raw_obs = obj.get("observations")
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
                out[cid] = CheckObservation(
                    check_id=cid,
                    state=state,  # type: ignore[arg-type]
                    value=val_str,
                    evidence=_to_evidence(item.get("evidence")),
                    route_used="judge",
                    inspected_unit_ids=inspected,
                    notes=str(item.get("notes", "")).strip(),
                )
        for chk in checks:
            if chk.id not in out:
                out[chk.id] = CheckObservation(
                    check_id=chk.id,
                    state="uncertain",
                    value=None,
                    evidence=[],
                    route_used="judge",
                    inspected_unit_ids=inspected,
                    notes="Judge omitted observation for this check_id.",
                )
        return out

    def scan_extra_contradictions(
        self,
        rubric: TaskRubric,
        chunk_units: list[DocUnit],
        context_headings: list[DocUnit] | None = None,
        *,
        anchor_results: list[AnchorExtractionResult] | None = None,
        derived_env: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        prompt = build_extra_contradiction_scan_prompt(
            rubric,
            chunk_units,
            context_headings=context_headings,
            anchor_results=anchor_results,
            derived_env=derived_env,
        )
        obj = self._complete_json(prompt)
        raw = obj.get("contradictions")
        if not isinstance(raw, list):
            raise ValueError("Full-doc scan judge response missing 'contradictions' list.")
        out: list[dict[str, Any]] = []
        for item in raw:
            if isinstance(item, dict) and item.get("unit_id") and item.get("quote"):
                out.append(
                    {
                        "unit_id": str(item["unit_id"]).strip(),
                        "quote": str(item["quote"]).strip(),
                        "reason": str(item.get("reason", "")).strip(),
                    }
                )
        return out
