"""Command-line entrypoint for Release Threader."""

from __future__ import annotations

import argparse
import sys

from .git import GitError, read_git_subjects
from .notes import build_release_notes


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate release notes from Conventional Commit subjects.")
    parser.add_argument("--from", dest="from_ref", help="Starting git ref, tag, or SHA.")
    parser.add_argument("--to", dest="to_ref", default="HEAD", help="Ending git ref, tag, or SHA.")
    parser.add_argument("--stdin", action="store_true", help="Read commit subjects from stdin.")
    parser.add_argument("--title", default="Release notes", help="Markdown title.")
    parser.add_argument("--output", help="Write notes to this path instead of stdout.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    try:
        lines = sys.stdin.read().splitlines() if args.stdin else read_git_subjects(args.from_ref, args.to_ref)
    except GitError as error:
        print(f"release-threader: {error}", file=sys.stderr)
        return 2

    notes = build_release_notes(lines, title=args.title)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(notes)
    else:
        print(notes, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
