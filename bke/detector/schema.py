from __future__ import annotations

import logging

import pandas as pd

from bke.models.schema import Schema
from bke.normalization.classifier import MetricClassifier
from bke.normalization.tokenizer import MetricTokenizer
from bke.utils.dataframe import normalize_dataframe_columns


class SchemaDetector:
    """Automatically identifies header, timestamp, metric, and identifier columns."""

    def __init__(self) -> None:
        self.logger = logging.getLogger(__name__)
        self.tokenizer = MetricTokenizer()
        self.classifier = MetricClassifier()

    def detect(self, dataframe: pd.DataFrame) -> Schema:
        """Return a detected schema for the supplied data frame."""
        normalized = normalize_dataframe_columns(dataframe)
        timestamp_candidates = [
            col
            for col in normalized.columns
            if "time" in col.lower() or "date" in col.lower()
        ]
        metric_columns = [
            col
            for col in normalized.columns
            if self._is_metric_column(col)
        ]
        identifier_columns = [
            col
            for col in normalized.columns
            if col not in timestamp_candidates + metric_columns and not normalized[col].isna().all()
        ]

        detected_schema = Schema(
            timestamp_column=timestamp_candidates[0] if timestamp_candidates else None,
            metric_columns=metric_columns,
            identifier_columns=identifier_columns,
        )
        self.logger.info(
            "Detected schema timestamp=%s metrics=%s identifiers=%s",
            detected_schema.timestamp_column,
            detected_schema.metric_columns,
            detected_schema.identifier_columns,
        )
        return detected_schema

    def _is_metric_column(self, column_name: str) -> bool:
        lowered = str(column_name).strip().lower()
        if "time" in lowered or "date" in lowered:
            return False
        tokens = self.tokenizer.tokenize(lowered)
        return self.classifier.score(tokens) >= 0.7
