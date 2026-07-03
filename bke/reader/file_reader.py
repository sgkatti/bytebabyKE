from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

from bke.models.exceptions import BKEError


class FileReader:
    """Reads vendor telemetry data from CSV or Excel files."""

    def __init__(self) -> None:
        self.logger = logging.getLogger(__name__)

    def read(self, input_path: Path) -> pd.DataFrame:
        """Read the input file and return a pandas DataFrame."""
        if input_path.suffix.lower() in {".csv"}:
            return self._read_csv(input_path)
        if input_path.suffix.lower() in {".xls", ".xlsx"}:
            return self._read_excel(input_path)
        raise BKEError(f"Unsupported input format: {input_path.suffix}")

    def _read_csv(self, input_path: Path) -> pd.DataFrame:
        self.logger.info("Reading CSV file %s", input_path)
        return pd.read_csv(input_path)

    def _read_excel(self, input_path: Path) -> pd.DataFrame:
        self.logger.info("Reading Excel file %s", input_path)
        return pd.read_excel(input_path)
