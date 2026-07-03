from __future__ import annotations

from typing import Iterable


class MetricClassifier:
    """Evaluates metric token sets and computes similarity scores."""

    METRIC_KEYWORDS = {
        "qfactor": {"q", "factor", "qfactor"},
        "prefecber": {"pre", "fec", "ber", "prefec", "prefecber"},
        "postfecber": {"post", "fec", "ber", "postfec", "postfecber"},
        "txpower": {"tx", "power", "pwr"},
        "rxpower": {"rx", "power", "pwr"},
        "osnr": {"osnr"},
        "pdl": {"pdl"},
        "dgd": {"dgd"},
        "cd": {"cd"},
        "laserbias": {"laser", "bias"},
        "temperature": {"temperature", "temp"},
    }

    def score(self, tokens: list[str]) -> float:
        """Compute a normalized confidence score for the token set."""
        if not tokens:
            return 0.0
        token_set = set(tokens)
        best_score = 0.0
        for keywords in self.METRIC_KEYWORDS.values():
            matches = len(token_set & keywords)
            if matches == 0:
                continue
            if token_set.issubset(keywords):
                score = 1.0
            else:
                score = matches / max(len(keywords), len(token_set))
            best_score = max(best_score, score)
        return round(best_score, 2)

    def classify(self, tokens: list[str]) -> str | None:
        """Return the best matched canonical metric identifier or None."""
        token_set = set(tokens)
        best_metric = None
        best_score = 0.0
        for metric_id, keywords in self.METRIC_KEYWORDS.items():
            matches = len(token_set & keywords)
            if matches == 0:
                continue
            if token_set.issubset(keywords):
                score = 1.0
            else:
                score = matches / max(len(keywords), len(token_set))
            if score > best_score:
                best_score = score
                best_metric = metric_id
        return best_metric if best_score >= 0.7 else None
