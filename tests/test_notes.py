from unittest import TestCase

from release_threader.notes import build_release_notes, suggested_bump
from release_threader.commits import parse_commits


class NotesTests(TestCase):
    def test_groups_features_and_fixes(self):
        notes = build_release_notes(
            [
                "feat(cli): add markdown output",
                "fix(parser): handle empty lines",
                "docs: add action example",
            ]
        )

        self.assertIn("Suggested version bump: minor", notes)
        self.assertIn("## Features", notes)
        self.assertIn("- cli: add markdown output", notes)
        self.assertIn("## Fixes", notes)
        self.assertIn("- parser: handle empty lines", notes)
        self.assertIn("## Maintainer checklist", notes)

    def test_major_bump_for_breaking_change(self):
        commits = parse_commits(["feat!: change config format"])

        self.assertEqual(suggested_bump(commits), "major")

    def test_empty_history_is_explicit(self):
        notes = build_release_notes([])

        self.assertIn("Suggested version bump: none", notes)
        self.assertIn("No commits found.", notes)
