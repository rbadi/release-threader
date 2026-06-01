from unittest import TestCase

from release_threader.commits import parse_commit


class CommitParsingTests(TestCase):
    def test_parses_scope(self):
        commit = parse_commit("feat(cli): add markdown output")

        self.assertEqual(commit.type, "feat")
        self.assertEqual(commit.scope, "cli")
        self.assertEqual(commit.description, "add markdown output")
        self.assertFalse(commit.breaking)

    def test_parses_breaking_change(self):
        commit = parse_commit("refactor(api)!: simplify options")

        self.assertEqual(commit.type, "refactor")
        self.assertEqual(commit.scope, "api")
        self.assertTrue(commit.breaking)

    def test_falls_back_for_plain_subject(self):
        commit = parse_commit("Update README")

        self.assertEqual(commit.type, "other")
        self.assertEqual(commit.display, "Update README")
