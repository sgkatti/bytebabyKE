from __future__ import annotations

import logging

from bke.config.settings import BKEConfig
from bke.exporters.json_exporter import JSONExporter
from bke.mapper.canonical import CanonicalMapper
from bke.reader.file_reader import FileReader
from bke.validator.checks import ValidationEngine
from bke.plugins.nokia.pss.adapter import NokiaPSSAdapter


class BKERunPipeline:
    """Orchestrates the end-to-end BKE data pipeline."""

    def __init__(self, config: BKEConfig) -> None:
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.reader = FileReader()
        self.plugin_adapter = NokiaPSSAdapter()
        self.mapper = CanonicalMapper()
        self.validator = ValidationEngine(confidence_threshold=config.confidence_threshold)
        self.exporter = JSONExporter()

    def execute(self) -> None:
        """Run the full data ingestion, normalization, validation, and export pipeline."""
        self.logger.debug("Reading input file %s", self.config.input_path)
        dataframe = self.reader.read(self.config.input_path)
        dataframe = self.plugin_adapter.prepare_dataframe(dataframe)

        self.logger.debug("Detecting schema for input data")
        schema = self.plugin_adapter.resolve_schema(dataframe)

        self.logger.debug("Mapping raw data to canonical objects")
        canonical_objects = self.mapper.map(dataframe, schema, self.config)

        self.logger.debug("Validating canonical objects")
        self.validator.validate(canonical_objects)

        self.logger.debug("Exporting canonical objects to %s", self.config.output_path)
        self.exporter.export(canonical_objects, self.config.output_path)
