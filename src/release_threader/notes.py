"""Release note generation."""

from __future__ import annotations

from collections import defaultdict

from .commits import Commit, parse_commits

SECTION_MAP = {
    "feat": "Features",
    "fix": "Fixes",
    "security": "Security",
    "sec": "Security",
    "docs": "Documentation",
    "doc": "Documentation",
    "perf": "Maintenance",
    "refactor": "Maintenance",
    "test": "Maintenance",
    "build": "Maintenance",
    "ci": "Maintenance",
    "chore": "Maintenance",
}

SECTION_ORDER = [
    "Breaking changes",
    "Features",
    "Fixes",
    "Security",
    "Documentation",
    "Maintenance",
    "Other changes",
]

CHECKLIST = [
    "Confirm CI is green",
    "Review dependency and security updates",
    "Update changelog or release page",
    "Tag the release",
    "Publish packages or images",
    "Announce the release where users expect updates",
]


def suggested_bump(commits: list[Commit]) -> str:
    if any(commit.breaking for commit in commits):
        return "major"
    if any(commit.type == "feat" for commit in commits):
        return "minor"
    if any(commit.type in {"fix", "security", "sec", "perf"} for commit in commits):
        return "patch"
    return "none"


def group_commits(commits: list[Commit]) -> dict[str, list[Commit]]:
    groups: dict[str, list[Commit]] = defaultdict(list)
    for commit in commits:
        if commit.breaking:
            groups["Breaking changes"].append(commit)
        else:
            groups[SECTION_MAP.get(commit.type, "Other changes")].append(commit)
    return groups


def build_release_notes(lines: list[str], title: str = "Release notes") -> str:
    commits = parse_commits(lines)
    groups = group_commits(commits)
    output = [
        f"# {title}",
        "",
        f"Suggested version bump: {suggested_bump(commits)}",
        "",
    ]

    if not commits:
        output.extend(["No commits found.", ""])
    for section in SECTION_ORDER:
        entries = groups.get(section, [])
        if not entries:
            continue
        output.extend([f"## {section}", ""])
        for commit in entries:
            output.append(f"- {commit.display}")
        output.append("")

    output.extend(["## Maintainer checklist", ""])
    output.extend(f"- [ ] {item}" for item in CHECKLIST)
    output.append("")
    return "\n".join(output)
