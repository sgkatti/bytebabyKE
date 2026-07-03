import json
from pathlib import Path

import pandas as pd

from bke.cli.command import main


def test_full_pipeline_generates_json(tmp_path: Path, monkeypatch) -> None:
    input_path = tmp_path / "sample.csv"
    output_path = tmp_path / "output.json"
    input_path.write_text(
        "timestamp,node,slot,port,QFACTOR_AVG,TX_PWR,OSNR\n"
        "2026-07-02T00:00:00,PSS-MUM-01,3,7,10.2,-5.1,16.5\n"
    )

    monkeypatch.setattr("sys.argv", ["python", "--input", str(input_path), "--output", str(output_path), "--vendor", "nokia", "--technology", "optical", "--verbose"])
    main()

    assert output_path.exists()
    data = json.loads(output_path.read_text())
    assert isinstance(data, list)
    assert data[0]["metric"] == "Optical.QFactor"
    assert data[1]["metric"] == "Optical.TxPower"
    assert data[2]["metric"] == "Optical.OSNR"
