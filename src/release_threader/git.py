"""Git helpers for Release Threader."""

from __future__ import annotations

import subprocess


class GitError(RuntimeError):
    """Raised when git cannot provide commit history."""


def read_git_subjects(from_ref: str | None = None, to_ref: str = "HEAD") -> list[str]:
    range_arg = f"{from_ref}..{to_ref}" if from_ref else to_ref
    command = ["git", "log", "--pretty=%s", range_arg]
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as error:
        stderr = error.stderr.strip() or "git log failed"
        raise GitError(stderr) from error
    return [line for line in result.stdout.splitlines() if line.strip()]
