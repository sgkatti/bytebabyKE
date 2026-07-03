from __future__ import annotations

import logging
import re
from datetime import datetime, timezone
from typing import Callable, ClassVar, Optional

import pandas as pd


class TimestampParser:
    """Parse raw timestamps into timezone-aware datetime objects."""

    _registry: ClassVar[dict[str, list[Callable[[str], Optional[datetime]]]]] = {}

    def __init__(self) -> None:
        self.logger = logging.getLogger(__name__)

    @classmethod
    def register_vendor_parser(cls, vendor: str) -> Callable[[Callable[[str], Optional[datetime]]], Callable[[str], Optional[datetime]]]:
        """Register a vendor-specific timestamp parser."""
        vendor_key = vendor.strip().lower()

        def decorator(parser: Callable[[str], Optional[datetime]]) -> Callable[[str], Optional[datetime]]:
            cls._registry.setdefault(vendor_key, []).append(parser)
            return parser

        return decorator

    def parse(self, raw_value: str | datetime | None, vendor: str) -> datetime | None:
        """Return a timezone-aware datetime for the provided raw timestamp."""
        if raw_value is None:
            return None

        if isinstance(raw_value, datetime):
            return self._normalize_datetime(raw_value)

        if isinstance(raw_value, str):
            raw_value = raw_value.strip()
            if raw_value == "":
                return None

            parsed = self._parse_vendor_timestamp(raw_value, vendor)
            if parsed is not None:
                return parsed

            parsed = self._parse_generic_timestamp(raw_value)
            if parsed is not None:
                return parsed

        self.logger.warning("Unable to parse timestamp value: %s", raw_value)
        return None

    def _parse_vendor_timestamp(self, raw_value: str, vendor: str) -> datetime | None:
        parsers = self._registry.get(vendor.strip().lower(), [])
        for parser in parsers:
            try:
                parsed = parser(raw_value)
            except Exception as exc:
                self.logger.debug("Vendor parser %s failed for %s: %s", vendor, raw_value, exc)
                continue
            if parsed is not None:
                return self._normalize_datetime(parsed)
        return None

    def _parse_generic_timestamp(self, raw_value: str) -> datetime | None:
        try:
            parsed = pd.to_datetime(raw_value)
        except (ValueError, TypeError, OverflowError) as exc:
            self.logger.debug("Generic timestamp parser failed for %s: %s", raw_value, exc)
            return None

        if pd.isna(parsed):
            return None

        datetime_value = parsed.to_pydatetime() if hasattr(parsed, "to_pydatetime") else parsed
        return self._normalize_datetime(datetime_value)

    def _normalize_datetime(self, value: datetime) -> datetime:
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        self.logger.debug("Timestamp parsed %s -> %s", value, value.isoformat().replace("+00:00", "Z"))
        return value


@TimestampParser.register_vendor_parser("nokia")
def _parse_nokia_timestamp(raw_value: str) -> datetime | None:
    """Parse Nokia PSS timestamp strings like yyyy/MM/dd HH:mm (GMT)."""
    if not re.fullmatch(r"\d{4}/\d{2}/\d{2} \d{2}:\d{2} \(GMT\)", raw_value):
        return None

    try:
        parsed = datetime.strptime(raw_value, "%Y/%m/%d %H:%M (GMT)")
    except ValueError:
        return None

    return parsed.replace(tzinfo=timezone.utc)
