# scripts/release.py

- sections · function · L57-L66 — def sections(text: str) -> list[tuple[str, str]]
- releases · function · L69-L94 — def releases(text: str) -> tuple[list[tuple[str, str, str]], list[str]]
- load · function · L97-L105 — def load() -> list[tuple[str, str, str]]
- git · function · L108-L111 — def git(*args: str) -> str
- cmd_check · function · L114-L118 — def cmd_check(_: argparse.Namespace) -> int
- frontmatter · function · L121-L125 — def frontmatter(text: str) -> str
- command_only_skills · function · L128-L134 — def command_only_skills(skills_dir: Path) -> set[str]
- intent_command_only · function · L137-L143 — def intent_command_only(text: str) -> set[str] | None
- skill_list_errors · function · L146-L154 — def skill_list_errors(actual: set[str], listed: set[str] | None) -> list[str]
- needs_changelog · function · L157-L166 — def needs_changelog(changed: list[str], skills_diff: str) -> bool
- cmd_check_skills · function · L169-L182 — def cmd_check_skills(args: argparse.Namespace) -> int
- cmd_release · function · L185-L214 — def cmd_release(args: argparse.Namespace) -> int
- main · function · L217-L228 — def main() -> int
