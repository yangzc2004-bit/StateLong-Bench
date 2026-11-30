from __future__ import annotations

import re
from typing import Any

_TOKEN_CHUNK_RE = re.compile(r"[A-Za-z0-9]+|[^\sA-Za-z0-9]")

try:
    import tiktoken  # type: ignore[import-not-found]

    _ENC = tiktoken.get_encoding("o200k_base")
    TOKENIZER_MODE = "o200k_base"
except Exception:
    _ENC = None
    TOKENIZER_MODE = "approx_o200k_fallback"


def count_tokens(text: str) -> int:
    """Count output tokens using o200k_base when tiktoken is installed, else deterministic fallback."""
    if not text:
        return 0
    if _ENC is not None:
        return len(_ENC.encode(text))
    # Calibrated English fallback: ~1.05x word/punct chunks closely approximates o200k_base
    chunks = _TOKEN_CHUNK_RE.findall(text)
    return max(1, int(round(len(chunks) * 1.05)))


def check_length_band(
    output_tokens: int,
    length_tier: str,
    length_design: dict[str, Any],
) -> tuple[bool, tuple[int, int]]:
    tiers = length_design.get("tiers", {})
    tier_cfg = tiers.get(length_tier, {})
    band = tier_cfg.get("suggested_review_band")
    if isinstance(band, list) and len(band) == 2:
        lo, hi = int(band[0]), int(band[1])
    elif length_tier == "32K":
        lo, hi = 28_800, 35_200
    else:
        lo, hi = 14_400, 17_600
    return (lo <= output_tokens <= hi), (lo, hi)
