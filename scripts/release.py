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
    release = sub.add_parser("release", help="tag and release new versions")
    release.add_argument("--dry-run", action="store_true")
    release.set_defaults(func=cmd_release)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
