"""Tests for timestamp normalization.

Two example tests pass today. Skipped tests marked TODO encode the v0.1
acceptance criteria in specs/001-timeline-eval/spec.md.
"""

from datetime import UTC, datetime

import pytest

from incident_timeline.events import parse_timestamp


def test_parse_iso_timestamp_with_z() -> None:
    assert parse_timestamp("2026-03-10T14:03:05Z") == datetime(
        2026, 3, 10, 14, 3, 5, tzinfo=UTC
    )


def test_parse_slack_timestamp() -> None:
    parsed = parse_timestamp("1773151445.000200")
    assert parsed == datetime(2026, 3, 10, 14, 4, 5, 200, tzinfo=UTC)


# --- TODO: implement and unskip ---


@pytest.mark.skip(reason="TODO: convert numeric offsets to UTC")
def test_parse_timestamp_with_offset_converts_to_utc() -> None:
    assert parse_timestamp("2026-03-10T09:03:05-05:00") == datetime(
        2026, 3, 10, 14, 3, 5, tzinfo=UTC
    )


@pytest.mark.skip(reason="TODO: reject timestamps without a time zone")
def test_parse_timestamp_without_zone_is_rejected() -> None:
    with pytest.raises(ValueError):
        parse_timestamp("2026-03-10T14:03:05")
