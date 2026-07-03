from __future__ import annotations

import pandas as pd


def normalize_dataframe_columns(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Normalize DataFrame column names for consistent schema detection."""
    normalized = dataframe.rename(columns=lambda name: str(name).strip())
    normalized.columns = [str(col).strip() for col in normalized.columns]
    return normalized
