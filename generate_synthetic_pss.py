from pathlib import Path

import pandas as pd


def generate_synthetic_nokia_pss(filename: Path) -> None:
    rows = [
        {
            "timestamp": "2026-07-02T00:00:00",
            "node": "PSS-MUM-01",
            "slot": "3",
            "port": "7",
            "QFACTOR_AVG": 10.2,
            "PRE_FEC_BER": 1.2e-3,
            "POST_FEC_BER": 2.7e-4,
            "TX_PWR": -5.1,
            "RX_PWR": -6.0,
            "OSNR": 16.5,
            "PDL_MAX": 0.2,
            "DGD_AVG": 5.4,
            "CD": 0.8,
            "LASER_BIAS": 6.3,
            "TEMPERATURE": 45.2,
        },
        {
            "timestamp": "2026-07-02T01:00:00",
            "node": "PSS-MUM-01",
            "slot": "3",
            "port": "7",
            "QFACTOR_AVG": 9.8,
            "PRE_FEC_BER": 1.4e-3,
            "POST_FEC_BER": 2.9e-4,
            "TX_PWR": -5.3,
            "RX_PWR": -5.8,
            "OSNR": 16.2,
            "PDL_MAX": 0.3,
            "DGD_AVG": 5.7,
            "CD": 0.7,
            "LASER_BIAS": 6.1,
            "TEMPERATURE": 44.9,
        },
        {
            "timestamp": "2026-07-02T02:00:00",
            "node": "PSS-MUM-01",
            "slot": "3",
            "port": "7",
            "QFACTOR_AVG": 10.5,
            "PRE_FEC_BER": 1.1e-3,
            "POST_FEC_BER": 2.4e-4,
            "TX_PWR": -5.0,
            "RX_PWR": -6.2,
            "OSNR": 16.8,
            "PDL_MAX": 0.1,
            "DGD_AVG": 5.2,
            "CD": 0.9,
            "LASER_BIAS": 6.5,
            "TEMPERATURE": 45.5,
        },
    ]

    dataframe = pd.DataFrame(rows)
    if filename.suffix.lower() == ".csv":
        dataframe.to_csv(filename, index=False)
    elif filename.suffix.lower() in {".xlsx", ".xls"}:
        dataframe.to_excel(filename, index=False)
    else:
        raise ValueError("Unsupported output extension. Use .csv or .xlsx")


if __name__ == "__main__":
    output_dir = Path.cwd() / "synthetic_samples"
    output_dir.mkdir(parents=True, exist_ok=True)
    generate_synthetic_nokia_pss(output_dir / "nokia_pss_optical_pm.xlsx")
    generate_synthetic_nokia_pss(output_dir / "nokia_pss_optical_pm.csv")
    print("Generated synthetic Nokia PSS PM files in", output_dir)
