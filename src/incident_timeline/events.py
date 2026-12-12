"""Timeline events and timestamp normalization.

Only :func:`parse_timestamp` is implemented, as a worked example with
passing tests. Everything else in v0.1 is yours to write. See
`specs/001-timeline-eval/spec.md` and the TODO tests in `tests/`.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime


@dataclass(frozen=True)
class Citation:
    """Where an event came from: source file and 1-based line number."""

    source: str
    line: int


@dataclass(frozen=True)
class Event:
    """One entry in the merged timeline."""

    timestamp: datetime
    source_type: str  # "slack", "log" or "deploy"
    actor: str
    summary: str
    citation: Citation


def parse_timestamp(value: str) -> datetime:
    """Parse an ISO 8601 or Slack timestamp and return an aware UTC datetime.

    Accepts:
    - ISO 8601 with `Z` or a numeric offset, e.g. `2026-03-10T14:03:05Z`
    - Slack `ts` values, e.g. `1773151445.000200`

    Raises `ValueError` for anything else, including ISO timestamps
    without a time zone.
    """
    text = value.strip()
    try:
        return datetime.fromtimestamp(float(text), tz=UTC)
    except ValueError:
        pass
    parsed = datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        raise ValueError(f"timestamp has no time zone: {value!r}")
    return parsed.astimezone(UTC)
