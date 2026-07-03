import pandas as pd

from bke.detector.schema import SchemaDetector
from bke.models.schema import Schema


def test_detect_schema_identifies_columns() -> None:
    data = {
        "timestamp": ["2026-01-01 00:00:00"],
        "node": ["PSS-MUM-01"],
        "QFACTOR_AVG": [10.2],
    }
    dataframe = pd.DataFrame(data)
    detector = SchemaDetector()
    schema = detector.detect(dataframe)

    assert isinstance(schema, Schema)
    assert schema.timestamp_column == "timestamp"
    assert schema.metric_columns == ["QFACTOR_AVG"]
    assert schema.identifier_columns == ["node"]
