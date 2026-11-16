import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import release  # noqa: E402

INTENT_LINE = (
    "- Some skills are set so only I can start them by command "
    "(`disable-model-invocation: true`): `grill-with-docs`, `how` and `why`. "
    "Asking for my intent is asking for those too."
)


def write_skill(root: Path, name: str, frontmatter: str) -> None:
    (root / name).mkdir()
    (root / name / "SKILL.md").write_text(f"---\nname: {name}\n{frontmatter}---\n\n# {name}\n")


class CommandOnlySkills(unittest.TestCase):
    def test_finds_only_skills_with_the_flag_in_frontmatter(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_skill(root, "how", "disable-model-invocation: true\n")
            write_skill(root, "tdd", "description: test first\n")
            (root / "tdd" / "SKILL.md").write_text(
                "---\nname: tdd\n---\n\nmentions disable-model-invocation: true in the body\n"
            )
            self.assertEqual(release.command_only_skills(root), {"how"})

    def test_empty_directory_has_none(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(release.command_only_skills(Path(tmp)), set())


class IntentCommandOnly(unittest.TestCase):
    def test_reads_the_names_after_the_flag(self):
        text = f"# Intent\n\n{INTENT_LINE}\n- Another line with `tdd`.\n"
        self.assertEqual(release.intent_command_only(text), {"grill-with-docs", "how", "why"})

    def test_missing_list_is_none(self):
        self.assertIsNone(release.intent_command_only("# Intent\n\nNo list here.\n"))


class SkillListErrors(unittest.TestCase):
    def test_reports_both_directions_of_drift(self):
        errors = release.skill_list_errors({"how", "correct"}, {"how", "why"})
        self.assertEqual(len(errors), 2)
        self.assertIn("correct", errors[0])
        self.assertIn("why", errors[1])

    def test_matching_lists_have_no_errors(self):
        self.assertEqual(release.skill_list_errors({"how"}, {"how"}), [])

    def test_missing_intent_list_is_an_error(self):
        self.assertEqual(len(release.skill_list_errors({"how"}, None)), 1)


class NeedsChangelog(unittest.TestCase):
    SKILL_EDIT = "+++ b/skills/tdd/SKILL.md\n@@ -3 +3 @@\n-old line\n+new line\n"
    SHA_ONLY = (
        "+++ b/skills/tdd/SKILL.md\n@@ -5 +5 @@\n"
        "-<!-- upstream: vendor/x/skills/tdd @ aaa -->\n"
        "+<!-- upstream: vendor/x/skills/tdd @ bbb -->\n"
    )

    def test_cases(self):
        cases = [
            ("skill edit without changelog", ["skills/tdd/SKILL.md"], self.SKILL_EDIT, True),
            ("skill edit with changelog", ["skills/tdd/SKILL.md", "CHANGELOG.md"], self.SKILL_EDIT, False),
            ("only an upstream sha changed", ["skills/tdd/SKILL.md"], self.SHA_ONLY, False),
            ("nothing under skills", ["README.md"], "", False),
            ("no changes", [], "", False),
        ]
        for name, changed, diff, expected in cases:
            with self.subTest(name):
                self.assertEqual(release.needs_changelog(changed, diff), expected)


class RepoIsConsistent(unittest.TestCase):
    def test_intent_matches_the_skills_in_this_repo(self):
        text = (release.SKILLS / "intent" / "SKILL.md").read_text()
        errors = release.skill_list_errors(
            release.command_only_skills(release.SKILLS) - {"intent"}, release.intent_command_only(text)
        )
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
