from __future__ import annotations

import json
import logging
from pathlib import Path

from bke.models.canonical import KnowledgeObject


class JSONExporter:
    """Exports canonical knowledge objects to JSON format."""

    def __init__(self) -> None:
        self.logger = logging.getLogger(__name__)

    def export(self, objects: list[KnowledgeObject], output_path: Path) -> None:
        """Write canonical objects to the configured JSON file."""
        output_data = [self._serialize(obj) for obj in objects]
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("w", encoding="utf-8") as handle:
            json.dump(output_data, handle, indent=2)
        self.logger.info("Exported %d canonical objects", len(objects))

    def _serialize(self, obj: KnowledgeObject) -> dict[str, object | None]:
        location = obj.observation.location
        return {
            "metric": obj.observation.metric,
            "value": obj.observation.value.value,
            "unit": obj.observation.value.unit,
            "vendor": obj.observation.vendor,
            "confidence": obj.observation.confidence,
            "source": obj.observation.source,
            "timestamp": obj.observation.timestamp.isoformat() if obj.observation.timestamp else None,
            "location": {
                "node": location.node if location else None,
                "slot": location.slot if location else None,
                "port": location.port if location else None,
            },
        }
