from __future__ import annotations

import logging
import sys


def configure_logging(verbose: bool = False) -> None:
    """Configure structured logging for the application."""
    log_level = logging.DEBUG if verbose else logging.INFO
    handler = logging.StreamHandler(stream=sys.stdout)
    formatter = logging.Formatter(
        fmt="%(asctime)s %(levelname)s %(name)s %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%S",
    )
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers = []
    root_logger.setLevel(log_level)
    root_logger.addHandler(handler)
