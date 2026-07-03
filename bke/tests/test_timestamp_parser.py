from __future__ import annotations

from datetime import datetime, timedelta, timezone

from bke.core.timestamp_parser import TimestampParser


def test_parse_valid_nokia_timestamp() -> None:
    parser = TimestampParser()

    parsed = parser.parse("2025/06/11 06:30 (GMT)", "nokia")

    assert parsed == datetime(2025, 6, 11, 6, 30, tzinfo=timezone.utc)


def test_parse_null_timestamp_returns_none() -> None:
    parser = TimestampParser()

    assert parser.parse(None, "nokia") is None


def test_parse_empty_timestamp_returns_none() -> None:
    parser = TimestampParser()

    assert parser.parse("", "nokia") is None


def test_parse_invalid_timestamp_returns_none() -> None:
    parser = TimestampParser()

    assert parser.parse("2025/13/01 00:00 (GMT)", "nokia") is None


def test_parse_leap_year_nokia_timestamp() -> None:
    parser = TimestampParser()

    parsed = parser.parse("2024/02/29 12:00 (GMT)", "nokia")

    assert parsed == datetime(2024, 2, 29, 12, 0, tzinfo=timezone.utc)


def test_parse_future_timestamp() -> None:
    parser = TimestampParser()

    parsed = parser.parse("2099/12/31 23:59 (GMT)", "nokia")

    assert parsed == datetime(2099, 12, 31, 23, 59, tzinfo=timezone.utc)


def test_parse_preserves_timezone_offset() -> None:
    parser = TimestampParser()

    parsed = parser.parse("2025-06-11T06:30:00+02:00", "unknown")

    assert parsed is not None
    assert parsed.utcoffset() == timezone(timedelta(hours=2)).utcoffset(parsed)
    assert parsed.tzinfo is not None
