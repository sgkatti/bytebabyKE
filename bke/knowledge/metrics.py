from __future__ import annotations

from typing import Iterable


class OpticalMetricCatalog:
    """Defines canonical optical metrics and their units."""

    CANONICAL_METRICS = {
        "Optical.QFactor": "dB",
        "Optical.PreFECBER": "BER",
        "Optical.PostFECBER": "BER",
        "Optical.TxPower": "dBm",
        "Optical.RxPower": "dBm",
        "Optical.OSNR": "dB",
        "Optical.PDL": "dB",
        "Optical.DGD": "ps",
        "Optical.CD": "ps/nm",
        "Optical.LaserBias": "mA",
        "Optical.Temperature": "C",
    }

    METRIC_ALIAS_MAP = {
        "qfactor": "Optical.QFactor",
        "prefecber": "Optical.PreFECBER",
        "postfecber": "Optical.PostFECBER",
        "txpower": "Optical.TxPower",
        "rxpower": "Optical.RxPower",
        "osnr": "Optical.OSNR",
        "pdl": "Optical.PDL",
        "dgd": "Optical.DGD",
        "cd": "Optical.CD",
        "laserbias": "Optical.LaserBias",
        "temperature": "Optical.Temperature",
    }

    def lookup(self, metric_key: str) -> str:
        """Return the canonical metric identifier for a classifier output key."""
        return self.METRIC_ALIAS_MAP.get(metric_key, "UNKNOWN")

    def unit(self, canonical_metric_id: str) -> str | None:
        """Return the unit for the canonical metric."""
        return self.CANONICAL_METRICS.get(canonical_metric_id)
