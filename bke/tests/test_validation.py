import pytest

from bke.models.canonical import KnowledgeObject, Location, MetricObservation, MetricValue
from bke.validator.checks import ValidationEngine
from bke.models.exceptions import ValidationError


def make_observation(confidence: float) -> KnowledgeObject:
    return KnowledgeObject(
        observation=MetricObservation(
            metric="Optical.QFactor",
            value=MetricValue(value=10.2, unit="dB"),
            vendor="Nokia",
            confidence=confidence,
            source="QFACTOR_AVG",
            timestamp=None,
            location=Location(node="PSS-MUM-01", slot="3", port="7"),
        ),
        raw_identifiers={"node": "PSS-MUM-01"},
    )


def test_validation_raises_for_low_confidence() -> None:
    validator = ValidationEngine(confidence_threshold=0.8)
    objects = [make_observation(0.5)]

    with pytest.raises(ValidationError):
        validator.validate(objects)
