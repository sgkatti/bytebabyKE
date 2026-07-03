from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Schema:
    """Canonical representation of a detected file schema."""

    timestamp_column: str | None
    metric_columns: List[str]
    identifier_columns: List[str]
