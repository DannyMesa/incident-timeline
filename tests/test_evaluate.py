"""TODO tests for `incident-timeline eval` using the cases in evals/cases/."""

from pathlib import Path

import pytest

CASES = Path(__file__).parent.parent / "evals" / "cases"


@pytest.mark.skip(reason="TODO: a faithful draft produces no findings (case 001)")
def test_faithful_draft_passes() -> None:
    raise NotImplementedError


@pytest.mark.skip(
    reason="TODO: flag events in the draft that no source supports (case 002)"
)
def test_unsupported_claim_is_flagged() -> None:
    raise NotImplementedError


@pytest.mark.skip(
    reason="TODO: flag key timeline events missing from the draft (case 003)"
)
def test_missing_key_event_is_flagged() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: flag draft events listed out of chronological order")
def test_order_mismatch_is_flagged() -> None:
    raise NotImplementedError


@pytest.mark.skip(reason="TODO: eval exits non-zero when there are findings")
def test_eval_exit_code_reflects_findings() -> None:
    raise NotImplementedError
