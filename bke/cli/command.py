from __future__ import annotations

import argparse
import logging
from pathlib import Path

from bke.config.settings import BKEConfig
from bke.core.pipeline import BKERunPipeline
from bke.utils.logging import configure_logging


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="bke",
        description="ByteBabyLabs Knowledge Engine CLI",
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input CSV or XLSX file.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to the output JSON file.",
    )
    parser.add_argument(
        "--vendor",
        required=True,
        choices=["nokia"],
        help="Vendor identifier.",
    )
    parser.add_argument(
        "--technology",
        required=True,
        choices=["optical"],
        help="Technology domain.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging.",
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    """CLI entry point for the BKE application."""
    parser = build_parser()
    args = parser.parse_args(argv)

    config = BKEConfig(
        input_path=Path(args.input),
        output_path=Path(args.output),
        vendor=args.vendor,
        technology=args.technology,
        verbose=args.verbose,
    )

    configure_logging(verbose=config.verbose)
    logger = logging.getLogger(__name__)
    logger.info("Starting BKE pipeline")

    pipeline = BKERunPipeline(config=config)
    pipeline.execute()

    logger.info("BKE pipeline completed successfully")
