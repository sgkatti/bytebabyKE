from __future__ import annotations

from abc import ABC, abstractmethod

import pandas as pd

from bke.models.schema import Schema


class PluginAdapter(ABC):
    """Defines the interface that all vendor plugins must implement."""

    @abstractmethod
    def prepare_dataframe(self, dataframe: pd.DataFrame) -> pd.DataFrame:
        """Normalize vendor-specific input data before schema detection."""

    @abstractmethod
    def resolve_schema(self, dataframe: pd.DataFrame) -> Schema:
        """Produce a detected schema object from the vendor-specific input."""
