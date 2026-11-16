#!/usr/bin/env python3
"""Check CHANGELOG.md and release the versions in it.

The repository has one version, kept in CHANGELOG.md:

    # Changelog

    ## Unreleased

    - tdd: what changed

    ## 1.1.0 - 2026-11-20

    - wayfinder: what changed

Commands:

    release.py check
        Check that CHANGELOG.md has the right shape: at most one Unreleased
        section, at the top, and MAJOR.MINOR.PATCH versions that go down
        the file from newest to oldest, each with a date.

    release.py check-skills [--base REF]
        Check the rules in AGENTS.md that tie skills to other files: the
        command-only list in skills/intent/SKILL.md matches every other skill
        whose frontmatter sets disable-model-invocation: true, and, with
        --base, a change under skills/ since REF also changes CHANGELOG.md
        (a change to an upstream comment alone doesn't count).

    release.py release [--dry-run]
        For every version in CHANGELOG.md with no v<version> tag yet, create
        the tag and a GitHub release with that version's notes. Needs the gh
        CLI and a token with contents: write.

Standard library only.
"""

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHANGELOG = ROOT / "CHANGELOG.md"
SKILLS = ROOT / "skills"
COMMAND_ONLY_FLAG = "(`disable-model-invocation: true`):"
UPSTREAM_COMMENT = re.compile(r"^<!-- upstream: .* -->$")
HEADING = re.compile(r"^## (.*?)\s*$")
RELEASE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*) - (\d{4}-\d{2}-\d{2})$")


def sections(text: str) -> list[tuple[str, str]]:
    """Split the changelog into (heading, notes) pairs, one per ## heading."""
    found: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        m = HEADING.match(line)
        if m:
            found.append((m.group(1), []))
        elif found:
            found[-1][1].append(line)
    return [(heading, "\n".join(body).strip()) for heading, body in found]


def releases(text: str) -> tuple[list[tuple[str, str, str]], list[str]]:
    """Return ([(version, date, notes)], errors), newest first."""
    out, errors = [], []
    previous = None
    for i, (heading, notes) in enumerate(sections(text)):
        if heading == "Unreleased":
            if i != 0:
                errors.append("'## Unreleased' must be the first section")
            continue
        m = RELEASE.match(heading)
        if not m:
            errors.append(f"'## {heading}' should be '## MAJOR.MINOR.PATCH - YYYY-MM-DD' or '## Unreleased'")
            continue
        version = tuple(int(p) for p in m.groups()[:3])
        date = m.group(4)
        try:
            datetime.date.fromisoformat(date)
        except ValueError:
            errors.append(f"'## {heading}' has an invalid date")
        if previous is not None and version >= previous:
            errors.append(f"'## {heading}' must be lower than the version above it")
        if not notes:
            errors.append(f"'## {heading}' has no notes")
        previous = version
        out.append((".".join(map(str, version)), date, notes))
    return out, errors


def load() -> list[tuple[str, str, str]]:
    if not CHANGELOG.exists():
        sys.exit("CHANGELOG.md not found")
    found, errors = releases(CHANGELOG.read_text())
    for error in errors:
        print(f"error: CHANGELOG.md: {error}", file=sys.stderr)
    if errors:
        sys.exit(1)
    return found


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout


def cmd_check(_: argparse.Namespace) -> int:
    found = load()
    latest = f"latest release {found[0][0]}" if found else "no releases yet"
    print(f"CHANGELOG.md is valid: {latest}.")
    return 0


def frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    return text[4:end] if end != -1 else ""


def command_only_skills(skills_dir: Path) -> set[str]:
    """Names of the skills whose frontmatter sets disable-model-invocation: true."""
    return {
        path.parent.name
        for path in skills_dir.glob("*/SKILL.md")
        if re.search(r"^disable-model-invocation:\s*true\s*$", frontmatter(path.read_text()), re.M)
    }


def intent_command_only(text: str) -> set[str] | None:
    """The skill names intent lists as command-only, or None if it has no such list."""
    for line in text.splitlines():
        if COMMAND_ONLY_FLAG in line:
            listed = line.split(COMMAND_ONLY_FLAG, 1)[1].split(". ", 1)[0]
            return set(re.findall(r"`([^`]+)`", listed))
    return None


def skill_list_errors(actual: set[str], listed: set[str] | None) -> list[str]:
    if listed is None:
        return ["skills/intent/SKILL.md has no command-only skill list"]
    errors = []
    if actual - listed:
        errors.append(f"command-only skills missing from intent's list: {', '.join(sorted(actual - listed))}")
    if listed - actual:
        errors.append(f"intent lists skills that aren't command-only: {', '.join(sorted(listed - actual))}")
    return errors


def needs_changelog(changed: list[str], skills_diff: str) -> bool:
    """Whether a change under skills/ is missing its CHANGELOG.md line."""
    if "CHANGELOG.md" in changed or not any(f.startswith("skills/") for f in changed):
        return False
    for line in skills_diff.splitlines():
        if line.startswith(("+++", "---")) or not line.startswith(("+", "-")):
            continue
        if not UPSTREAM_COMMENT.match(line[1:].strip()):
            return True
    return False


def cmd_check_skills(args: argparse.Namespace) -> int:
    intent = (SKILLS / "intent" / "SKILL.md").read_text()
    errors = skill_list_errors(command_only_skills(SKILLS) - {"intent"}, intent_command_only(intent))
    if args.base:
        changed = git("diff", "--name-only", f"{args.base}...HEAD").split()
        diff = git("diff", "-U0", f"{args.base}...HEAD", "--", "skills/")
        if needs_changelog(changed, diff):
            errors.append("skills/ changed but CHANGELOG.md didn't: add a line under '## Unreleased'")
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    if errors:
        return 1
    print("Skills are consistent with intent and CHANGELOG.md.")
    return 0


def cmd_release(args: argparse.Namespace) -> int:
    found = load()
    tags = set(git("tag", "--list", "v*").split())
    target = git("rev-parse", "HEAD").strip()
    new = [r for r in found if f"v{r[0]}" not in tags]
    if not new:
        print("Nothing to release: every version in CHANGELOG.md is already tagged.")
        return 0

    newest = found[0][0]
    with tempfile.TemporaryDirectory() as tmp:
        for version, date, notes in reversed(new):  # oldest first
            tag = f"v{version}"
            if args.dry_run:
                print(f"would release {tag} ({date})\n{notes}\n")
                continue
            notes_file = Path(tmp) / f"{tag}.md"
            notes_file.write_text(notes + "\n")
            subprocess.run(
                [
                    "gh", "release", "create", tag,
                    "--title", tag,
                    "--notes-file", str(notes_file),
                    "--target", target,
                    f"--latest={'true' if version == newest else 'false'}",
                ],
                cwd=ROOT, check=True,
            )
            print(f"released {tag}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="check CHANGELOG.md").set_defaults(func=cmd_check)
    skills = sub.add_parser("check-skills", help="check skills against intent and CHANGELOG.md")
    skills.add_argument("--base", help="ref to compare against for the changelog rule")
    skills.set_defaults(func=cmd_check_skills)
    release = sub.add_parser("release", help="tag and release new versions")
    release.add_argument("--dry-run", action="store_true")
    release.set_defaults(func=cmd_release)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
