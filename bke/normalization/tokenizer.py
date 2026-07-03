from __future__ import annotations

import re


class MetricTokenizer:
    """Converts raw metric labels into semantic tokens."""

    TOKEN_PATTERN = re.compile(r"[A-Z][A-Z0-9]*|[a-z]+|\d+")
    ABBREVIATION_MAP = {
        "qfactor": ["q", "factor"],
        "pre": ["pre"],
        "post": ["post"],
        "fec": ["fec"],
        "ber": ["ber"],
        "tx": ["tx"],
        "rx": ["rx"],
        "pwr": ["power"],
        "osnr": ["osnr"],
        "pdl": ["pdl"],
        "dgd": ["dgd"],
        "cd": ["cd"],
        "laser": ["laser"],
        "bias": ["bias"],
        "temp": ["temperature"],
    }

    IGNORED_TOKENS = {"avg", "max", "min", "mean", "average"}

    def tokenize(self, raw_name: str) -> list[str]:
        """Return semantic tokens for a metric name."""
        normalized = raw_name.strip().lower().replace("-", "_")
        if not normalized:
            return []

        candidates = self.TOKEN_PATTERN.findall(normalized.upper())
        tokens: list[str] = []
        for candidate in candidates:
            normalized_candidate = candidate.lower()
            if normalized_candidate in self.IGNORED_TOKENS:
                continue
            if normalized_candidate in self.ABBREVIATION_MAP:
                tokens.extend(self.ABBREVIATION_MAP[normalized_candidate])
            elif normalized_candidate.isdigit():
                tokens.append(normalized_candidate)
            else:
                tokens.append(normalized_candidate)
        return tokens
