"""Tests for the command-line interface."""

import pytest

from incident_timeline.cli import main


def test_help_lists_subcommands(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "build" in out
    assert "eval" in out


def test_no_command_prints_help(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert "usage: incident-timeline" in capsys.readouterr().out


def test_build_is_not_implemented_yet(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["build", "--logs", "tests/fixtures/logs.jsonl"]) == 2
    assert "not implemented" in capsys.readouterr().err
