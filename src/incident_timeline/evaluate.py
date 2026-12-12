"""Check a postmortem draft against the timeline. Not implemented yet."""

from __future__ import annotations

from dataclasses import dataclass

from incident_timeline.events import Event


@dataclass(frozen=True)
class Finding:
    """One problem found in a draft."""

    kind: str  # "unsupported_claim", "order_mismatch" or "missing_key_event"
    detail: str
    draft_line: int | None = None


def evaluate_draft(draft: str, events: list[Event]) -> list[Finding]:
    """Return findings for `draft` compared with `events`.

    An empty list means the draft passed every check.
    """
    raise NotImplementedError("TODO: evaluate a draft postmortem")
