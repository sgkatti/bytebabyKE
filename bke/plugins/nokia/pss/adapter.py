from __future__ import annotations

import pandas as pd

from bke.detector.schema import SchemaDetector
from bke.plugins.base import PluginAdapter
from bke.models.schema import Schema


class NokiaPSSAdapter(PluginAdapter):
    """Vendor-specific adapter for Nokia 1830 PSS input conventions."""

    def prepare_dataframe(self, dataframe: pd.DataFrame) -> pd.DataFrame:
        """Apply Nokia PSS-specific normalization before schema detection."""
        dataframe = dataframe.rename(columns=lambda column: str(column).strip())
        return dataframe

    def resolve_schema(self, dataframe: pd.DataFrame) -> Schema:
        """Return a schema object that the pipeline can consume."""
        detector = SchemaDetector()
        return detector.detect(dataframe)
