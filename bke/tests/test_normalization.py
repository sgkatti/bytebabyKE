from bke.normalization.classifier import MetricClassifier
from bke.normalization.tokenizer import MetricTokenizer


def test_tokenizer_splits_compound_metric_names() -> None:
    tokenizer = MetricTokenizer()
    tokens = tokenizer.tokenize("QFACTOR_AVG")

    assert "q" in tokens or "qfactor" in tokens
    assert "factor" in tokens


def test_classifier_scores_known_metric() -> None:
    classifier = MetricClassifier()
    score = classifier.score(["q", "factor"])

    assert score >= 0.7


def test_classifier_returns_none_for_unknown_metric() -> None:
    classifier = MetricClassifier()
    result = classifier.classify(["unknown", "metric"])

    assert result is None
