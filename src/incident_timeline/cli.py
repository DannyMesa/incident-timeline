"""Command-line entry point for `incident-timeline`."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from incident_timeline import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="incident-timeline",
        description=(
            "Build a cited incident timeline from exported Slack, logs and "
            "deploys, and check postmortem drafts against it."
        ),
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")

    build = subparsers.add_parser(
        "build", help="Merge sources into one timeline with citations."
    )
    build.add_argument("--slack", help="Slack export JSON file.")
    build.add_argument("--logs", help="JSONL log file.")
    build.add_argument("--deploys", help="Deploys CSV file.")
    build.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format (default: markdown).",
    )
    build.add_argument(
        "-o", "--output", help="Write output to this file (default: stdout)."
    )
    build.set_defaults(handler=_not_implemented)

    evaluate = subparsers.add_parser(
        "eval", help="Check a postmortem draft against the timeline."
    )
    evaluate.add_argument("draft", help="Draft postmortem in Markdown.")
    evaluate.add_argument("--slack", help="Slack export JSON file.")
    evaluate.add_argument("--logs", help="JSONL log file.")
    evaluate.add_argument("--deploys", help="Deploys CSV file.")
    evaluate.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text).",
    )
    evaluate.set_defaults(handler=_not_implemented)

    return parser


def _not_implemented(args: argparse.Namespace) -> int:
    print(f"incident-timeline {args.command}: not implemented yet.", file=sys.stderr)
    return 2


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    return args.handler(args)
