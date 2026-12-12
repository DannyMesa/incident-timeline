"""TODO tests for `incident-timeline build` (all skipped)."""

from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.mark.skip(reason="TODO: read Slack export messages with citations")
def test_reads_slack_export() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: read JSONL logs with line citations")
def test_reads_jsonl_logs() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: read deploys CSV with line citations")
def test_reads_deploys_csv() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: merge all sources into one UTC-ordered timeline")
def test_merges_sources_in_utc_order() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: equal timestamps keep a deterministic order")
def test_equal_timestamps_have_stable_order() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: every timeline entry cites source file and line")
def test_every_entry_has_a_citation() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: same inputs produce byte-identical output")
def test_output_is_deterministic() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: malformed records are reported, not silently dropped")
def test_malformed_records_are_reported() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: build works with only a subset of sources")
def test_build_with_one_source() -> None:
    raise NotImplementedError
