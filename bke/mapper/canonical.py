from __future__ import annotations

import logging
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from bke.config.settings import BKEConfig
from bke.core.timestamp_parser import TimestampParser
from bke.detector.schema import Schema
from bke.knowledge.metrics import OpticalMetricCatalog
from bke.models.canonical import KnowledgeObject, Location, MetricObservation, MetricValue
from bke.models.exceptions import BKEError
from bke.normalization.classifier import MetricClassifier
from bke.normalization.tokenizer import MetricTokenizer


class CanonicalMapper:
    """Maps raw telemetry values into canonical metric observations."""

    def __init__(self) -> None:
        self.logger = logging.getLogger(__name__)
        self.tokenizer = MetricTokenizer()
        self.classifier = MetricClassifier()
        self.catalog = OpticalMetricCatalog()
        self.timestamp_parser = TimestampParser()

    def map(self, dataframe: pd.DataFrame, schema: Schema, config: BKEConfig) -> list[KnowledgeObject]:
        """Create canonical knowledge objects from the source DataFrame."""
        if not schema.metric_columns:
            raise BKEError("No metric columns were detected in the input file.")

        records: list[KnowledgeObject] = []
        for _, row in dataframe.iterrows():
            raw_identifiers = self._extract_identifiers(row, schema.identifier_columns)
            timestamp = self._extract_timestamp(row, schema.timestamp_column, config.vendor)
            location = Location(
                node=raw_identifiers.get("node"),
                slot=raw_identifiers.get("slot"),
                port=raw_identifiers.get("port"),
            )
            for metric_name in schema.metric_columns:
                raw_value = row.get(metric_name)
                if pd.isna(raw_value):
                    continue
                canonical_metric = self._map_metric(metric_name, raw_value, config)
                # _map_metric returns None for non-numeric/missing tokens
                if canonical_metric is None:
                    continue
                observation = MetricObservation(
                    metric=canonical_metric["metric"],
                    value=MetricValue(value=canonical_metric["value"], unit=canonical_metric.get("unit")),
                    vendor=config.vendor.title(),
                    confidence=canonical_metric["confidence"],
                    source=metric_name,
                    timestamp=timestamp,
                    location=location,
                )
                records.append(KnowledgeObject(observation=observation, raw_identifiers=raw_identifiers))

        self.logger.info("Mapped %d records to canonical observations", len(records))
        return records

    def _extract_identifiers(self, row: pd.Series, identifier_columns: list[str]) -> dict[str, str | None]:
        return {
            str(column).strip().lower(): str(row.get(column)).strip()
            for column in identifier_columns
            if not pd.isna(row.get(column))
        }

    def _extract_timestamp(
        self, row: pd.Series, timestamp_column: str | None, vendor: str
    ) -> datetime | None:
        if timestamp_column is None:
            return None
        value = row.get(timestamp_column)
        if pd.isna(value):
            return None
        parsed = self.timestamp_parser.parse(value, vendor)
        if parsed is None:
            self.logger.warning("Unable to parse timestamp value: %s", value)
        return parsed

    def _map_metric(self, raw_name: str, raw_value: Any, config: BKEConfig) -> dict[str, Any] | None:
        tokens = self.tokenizer.tokenize(raw_name)
        confidence = self.classifier.score(tokens)
        canonical_key = self.classifier.classify(tokens)
        if confidence < config.confidence_threshold or canonical_key is None:
            metric_id = "UNKNOWN"
            unit = None
            confidence = float(confidence)
        else:
            metric_id = self.catalog.lookup(canonical_key)
            unit = self.catalog.unit(metric_id)
            confidence = float(confidence)

        # Treat common non-numeric tokens as missing and skip the metric
        if isinstance(raw_value, str):
            token = raw_value.strip().upper()
            missing_tokens = {"NS", "NA", "N/A", "ND", "NULL", "NONE", "-", "--", ""}
            if token in missing_tokens:
                self.logger.debug("Skipping non-numeric token for %s: %s", raw_name, raw_value)
                return None

        try:
            value = float(raw_value)
        except (TypeError, ValueError) as exc:
            raise BKEError(f"Non-numeric metric value for {raw_name}: {raw_value}") from exc

        return {
            "metric": metric_id,
            "value": value,
            "unit": unit,
            "confidence": confidence,
        }
