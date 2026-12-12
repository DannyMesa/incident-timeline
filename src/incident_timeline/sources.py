"""Readers for the three input formats. Not implemented yet.

Each reader should return a list of events with citations that point at the
file and line the event came from.

Slack export: a JSON array of messages. Each message has `ts` (epoch
seconds), `user` and `text`. Thread replies may also be stored in
separate files by export tools; decide whether v0.1 reads them.

JSONL logs: one JSON object per line with `timestamp`, `level`,
`service` and `message`.

Deploys CSV: header `timestamp,service,version,commit`.
"""

from __future__ import annotations

from pathlib import Path

from incident_timeline.events import Event


def read_slack_export(path: Path) -> list[Event]:
    raise NotImplementedError("TODO: read a Slack export JSON file")


def read_jsonl_logs(path: Path) -> list[Event]:
    raise NotImplementedError("TODO: read a JSONL log file")


def read_deploys_csv(path: Path) -> list[Event]:
    raise NotImplementedError("TODO: read a deploys CSV file")
