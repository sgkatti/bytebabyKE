from pathlib import Path

import pandas as pd

from bke.reader.file_reader import FileReader


def test_read_pm_sample() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    sample = repo_root / "synthetic_samples" / "nokia_pss_optical_pm.csv"
    assert sample.exists(), f"Sample not found: {sample}"

    reader = FileReader()
    df = reader.read(sample)

    assert isinstance(df, pd.DataFrame)
    assert not df.empty

    # Basic column checks for PM data
    expected_columns = {"timestamp", "node", "slot", "port", "QFACTOR_AVG"}
    assert expected_columns.issubset(set(df.columns))
