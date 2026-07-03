from pathlib import Path

import pandas as pd

from bke.reader.file_reader import FileReader


def test_read_csv(tmp_path: Path) -> None:
    file_path = tmp_path / "data.csv"
    file_path.write_text("column1,column2\n1,2\n3,4\n")

    reader = FileReader()
    dataframe = reader.read(file_path)

    assert isinstance(dataframe, pd.DataFrame)
    assert list(dataframe.columns) == ["column1", "column2"]
    assert dataframe.shape == (2, 2)
