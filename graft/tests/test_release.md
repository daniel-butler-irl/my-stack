# tests/test_release.py

- write_skill · function · L17-L19 — def write_skill(root: Path, name: str, frontmatter: str) -> None
- CommandOnlySkills · class · L22-L35 — class CommandOnlySkills(unittest.TestCase)
- test_finds_only_skills_with_the_flag_in_frontmatter · method · L23-L31 — def test_finds_only_skills_with_the_flag_in_frontmatter(self)
- test_empty_directory_has_none · method · L33-L35 — def test_empty_directory_has_none(self)
- IntentCommandOnly · class · L38-L44 — class IntentCommandOnly(unittest.TestCase)
- test_reads_the_names_after_the_flag · method · L39-L41 — def test_reads_the_names_after_the_flag(self)
- test_missing_list_is_none · method · L43-L44 — def test_missing_list_is_none(self)
- SkillListErrors · class · L47-L58 — class SkillListErrors(unittest.TestCase)
- test_reports_both_directions_of_drift · method · L48-L52 — def test_reports_both_directions_of_drift(self)
- test_matching_lists_have_no_errors · method · L54-L55 — def test_matching_lists_have_no_errors(self)
- test_missing_intent_list_is_an_error · method · L57-L58 — def test_missing_intent_list_is_an_error(self)
- NeedsChangelog · class · L61-L79 — class NeedsChangelog(unittest.TestCase)
- test_cases · method · L69-L79 — def test_cases(self)
- RepoIsConsistent · class · L82-L88 — class RepoIsConsistent(unittest.TestCase)
- test_intent_matches_the_skills_in_this_repo · method · L83-L88 — def test_intent_matches_the_skills_in_this_repo(self)
