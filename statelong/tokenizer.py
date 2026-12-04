from __future__ import annotations

import re
import warnings

from .schema import LengthTier

try:
    import tiktoken  # type: ignore

    _ENC = tiktoken.get_encoding("o200k_base")
    TOKENIZER_MODE = "tiktoken:o200k_base"
except Exception:  # pragma: no cover
    _ENC = None
    TOKENIZER_MODE = "heuristic_o200k_approx"
    warnings.warn(
        "tiktoken o200k_base unavailable; falling back to heuristic_o200k_approx token counter.",
        RuntimeWarning,
        stacklevel=2,
    )

_APPROX_TOKEN_RE = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?|[^\sA-Za-z0-9]")

# Asymmetric length bands: [0.85 * target, 1.30 * target]
# Strict lower floor to prevent short-output gaming; generous upper band to avoid penalizing thorough prose.
TIER_TARGET_TOKENS: dict[LengthTier, int] = {
    "16K": 16_000,
    "32K": 32_000,
}

TIER_BANDS: dict[LengthTier, tuple[int, int]] = {
    "16K": (13_600, 20_800),
    "32K": (27_200, 41_600),
}


def count_tokens(text: str) -> int:
    if not text:
        return 0
    if _ENC is not None:
        return len(_ENC.encode(text))
    return len(_APPROX_TOKEN_RE.findall(text))


def check_length_band(tokens: int, tier: LengthTier) -> bool:
    lo, hi = TIER_BANDS[tier]
    return lo <= tokens <= hi


def compute_length_factor(tokens: int, tier: LengthTier) -> float:
    """Asymmetric soft length multiplier in [0.0, 1.0].

    - Inside [0.85 * target, 1.30 * target]: 1.0 (zero penalty)
    - Below band_min: linear decay `tokens / band_min`
    - Above band_max: gentle decay `band_max / tokens`
    """
    if tokens <= 0:
        return 0.0
    lo, hi = TIER_BANDS[tier]
    if tokens < lo:
        return round(tokens / lo, 6)
    if tokens > hi:
        return round(hi / tokens, 6)
    return 1.0
