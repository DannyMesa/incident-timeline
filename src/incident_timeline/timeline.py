"""Merge events from several sources into one ordered timeline. Not implemented yet."""

from __future__ import annotations

from collections.abc import Iterable

from incident_timeline.events import Event


def merge_events(*sources: Iterable[Event]) -> list[Event]:
    """Return all events ordered by UTC timestamp.

    The spec requires a stable, deterministic order for equal timestamps.
    """
    raise NotImplementedError("TODO: merge and sort events")


def render_markdown(events: list[Event]) -> str:
    raise NotImplementedError("TODO: render the timeline as Markdown with citations")


def render_json(events: list[Event]) -> str:
    raise NotImplementedError("TODO: render the timeline as JSON with citations")
