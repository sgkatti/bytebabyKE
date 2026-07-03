from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class Location:
    """Represents the physical or logical location of a metric measurement."""

    node: str | None = None
    slot: str | None = None
    port: str | None = None


@dataclass(frozen=True)
class MetricValue:
    """Represents a metric value and its unit."""

    value: float
    unit: str | None = None


@dataclass(frozen=True)
class MetricObservation:
    """A single observed measurement for a canonical metric."""

    metric: str
    value: MetricValue
    vendor: str
    confidence: float
    source: str
    timestamp: datetime | None = None
    location: Location | None = None


@dataclass(frozen=True)
class KnowledgeObject:
    """Encapsulates one or more canonical metric observations with metadata."""

    observation: MetricObservation
    raw_identifiers: dict[str, Any]
