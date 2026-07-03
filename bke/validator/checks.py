from __future__ import annotations

import logging
from collections import defaultdict
from datetime import datetime
from typing import Iterable

from bke.models.canonical import KnowledgeObject, MetricObservation
from bke.models.exceptions import ValidationError


class ValidationEngine:
    """Validates canonical knowledge objects before export."""

    def __init__(self, confidence_threshold: float = 0.7) -> None:
        self.logger = logging.getLogger(__name__)
        self.confidence_threshold = confidence_threshold

    def validate(self, objects: list[KnowledgeObject]) -> None:
        """Run validation checks across canonical objects."""
        self._check_missing_values(objects)
        self._check_duplicate_timestamps(objects)
        self._check_confidence(objects)

    def _check_missing_values(self, objects: list[KnowledgeObject]) -> None:
        for obj in objects:
            observation = obj.observation
            if observation.value.value is None or observation.metric == "UNKNOWN":
                raise ValidationError(f"Missing or unknown metric mapping for source {observation.source}")

    def _check_duplicate_timestamps(self, objects: list[KnowledgeObject]) -> None:
        timestamp_counts: dict[datetime, int] = defaultdict(int)
        for obj in objects:
            if obj.observation.timestamp is not None:
                timestamp_counts[obj.observation.timestamp] += 1
        duplicates = [t for t, count in timestamp_counts.items() if count > 1]
        if duplicates:
            self.logger.warning("Found duplicate timestamps in canonical objects: %s", duplicates)

    def _check_confidence(self, objects: list[KnowledgeObject]) -> None:
        failures = [
            obj
            for obj in objects
            if obj.observation.confidence < self.confidence_threshold
        ]
        if failures:
            metric_names = {obj.observation.metric for obj in failures}
            raise ValidationError(
                f"Found canonical observations below confidence threshold: {metric_names}"
            )
