"""Conventional Commit parsing."""

from __future__ import annotations

import re
from dataclasses import dataclass

HEADER_RE = re.compile(
    r"^(?P<type>[a-zA-Z]+)(?:\((?P<scope>[^)]+)\))?(?P<breaking>!)?:\s*(?P<description>.+)$"
)


@dataclass(frozen=True)
class Commit:
    raw: str
    type: str
    scope: str | None
    description: str
    breaking: bool = False

    @property
    def display(self) -> str:
        prefix = f"{self.scope}: " if self.scope else ""
        return f"{prefix}{self.description}"


def parse_commit(line: str) -> Commit:
    raw = line.strip()
    match = HEADER_RE.match(raw)
    if not match:
        return Commit(raw=raw, type="other", scope=None, description=raw, breaking=False)
    return Commit(
        raw=raw,
        type=match.group("type").lower(),
        scope=match.group("scope"),
        description=match.group("description").strip(),
        breaking=bool(match.group("breaking")),
    )


def parse_commits(lines: list[str]) -> list[Commit]:
    return [parse_commit(line) for line in lines if line.strip()]
