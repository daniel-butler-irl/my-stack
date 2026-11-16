#!/usr/bin/env python3
"""Version, check and release the skills in skills/.

Each skill carries its own semantic version in its SKILL.md frontmatter:

    metadata:
      version: "1.2.0"

Commands:

    skills.py bump <skill> <major|minor|patch>
        Raise a skill's version in place.

    skills.py check [--base <rev>]
        Check every skill has a valid version and a name that matches its
        directory. With --base, also check that every skill changed since
        <rev> has a higher version than it had at <rev>.

    skills.py release [--dry-run]
        For every skill whose current version has no tag yet, create the tag
        <skill>/v<version> and a GitHub release with the skill as a zip.
        Needs the gh CLI and a token with contents: write.

Standard library only, so it runs anywhere Python 3.9+ does.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = "skills"
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
VERSION_LINE = re.compile(r'^  version:\s*["\']?([^"\'\s#]+)["\']?\s*(#.*)?$')
UPSTREAM_LINE = re.compile(r"^<!-- upstream: .* -->$")


# --- git -------------------------------------------------------------------


def git(*args: str, check: bool = True) -> str:
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=False
    )
    if check and result.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{result.stderr.strip()}")
    return result.stdout


def tree(rev: str, skill: str) -> dict[str, str]:
    """Map each file path in the skill at <rev> to its contents."""
    files = {}
    for path in git("ls-tree", "-r", "--name-only", rev, "--", f"{SKILLS}/{skill}").splitlines():
        files[path] = git("show", f"{rev}:{path}")
    return files


# --- frontmatter -----------------------------------------------------------


def frontmatter_bounds(lines: list[str]) -> tuple[int, int]:
    """Return the indexes of the opening and closing --- lines."""
    if not lines or lines[0].rstrip("\n") != "---":
        raise ValueError("SKILL.md must start with --- frontmatter on line 1")
    for i in range(1, len(lines)):
        if lines[i].rstrip("\n") == "---":
            return 0, i
    raise ValueError("SKILL.md frontmatter has no closing ---")


def metadata_block(lines: list[str], end: int) -> tuple[int | None, int]:
    """Return the index of the top-level metadata: line and the end of its block."""
    for i in range(1, end):
        if lines[i].rstrip("\n") == "metadata:":
            j = i + 1
            while j < end and (lines[j].startswith(" ") or not lines[j].strip()):
                j += 1
            return i, j
    return None, end


def read_field(text: str, field: str) -> str | None:
    lines = text.splitlines(keepends=True)
    _, end = frontmatter_bounds(lines)
    for line in lines[1:end]:
        m = re.match(rf"^{field}:\s*(.*?)\s*$", line)
        if m:
            return m.group(1).strip("\"'")
    return None


def read_version(text: str) -> str | None:
    lines = text.splitlines(keepends=True)
    _, end = frontmatter_bounds(lines)
    meta, meta_end = metadata_block(lines, end)
    if meta is None:
        return None
    for line in lines[meta + 1 : meta_end]:
        m = VERSION_LINE.match(line.rstrip("\n"))
        if m:
            return m.group(1)
    return None


def write_version(text: str, version: str) -> str:
    lines = text.splitlines(keepends=True)
    _, end = frontmatter_bounds(lines)
    meta, meta_end = metadata_block(lines, end)
    new = f'  version: "{version}"\n'
    if meta is None:
        lines[end:end] = ["metadata:\n", new]
    else:
        for i in range(meta + 1, meta_end):
            if VERSION_LINE.match(lines[i].rstrip("\n")):
                lines[i] = new
                break
        else:
            lines.insert(meta + 1, new)
    return "".join(lines)


def without_bookkeeping(text: str) -> str:
    """Drop the version and upstream comment, which change without the skill changing."""
    lines = text.splitlines(keepends=True)
    try:
        _, end = frontmatter_bounds(lines)
    except ValueError:
        return text
    kept = []
    for i, line in enumerate(lines):
        stripped = line.rstrip("\n")
        if i < end and VERSION_LINE.match(stripped):
            continue
        if UPSTREAM_LINE.match(stripped):
            continue
        kept.append(line)
    return "".join(kept)


# --- versions --------------------------------------------------------------


def parse(version: str) -> tuple[int, int, int]:
    m = SEMVER.match(version)
    if not m:
        raise ValueError(f"{version!r} is not a MAJOR.MINOR.PATCH version")
    return tuple(int(part) for part in m.groups())  # type: ignore[return-value]


def bumped(version: str, part: str) -> str:
    major, minor, patch = parse(version)
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def skill_names() -> list[str]:
    return sorted(p.parent.name for p in (ROOT / SKILLS).glob("*/SKILL.md"))


def tag_for(skill: str, version: str) -> str:
    return f"{skill}/v{version}"


# --- commands --------------------------------------------------------------


def cmd_bump(args: argparse.Namespace) -> int:
    path = ROOT / SKILLS / args.skill / "SKILL.md"
    if not path.exists():
        sys.exit(f"No skill at {path.relative_to(ROOT)}")
    text = path.read_text()
    current = read_version(text) or "0.0.0"
    new = bumped(current, args.part)
    path.write_text(write_version(text, new))
    print(f"{args.skill}: {current} -> {new}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    errors = []

    for skill in skill_names():
        text = (ROOT / SKILLS / skill / "SKILL.md").read_text()
        try:
            name = read_field(text, "name")
            version = read_version(text)
        except ValueError as e:
            errors.append(f"{skill}: {e}")
            continue
        if name != skill:
            errors.append(f"{skill}: name is {name!r}, but the directory is {skill!r}")
        if version is None:
            errors.append(f"{skill}: no metadata.version in the frontmatter")
            continue
        try:
            parse(version)
        except ValueError as e:
            errors.append(f"{skill}: {e}")

    if args.base:
        base = git("merge-base", args.base, "HEAD").strip()
        changed = {
            path.split("/")[1]
            for path in git("diff", "--name-only", base, "HEAD", "--", SKILLS).splitlines()
            if path.count("/") >= 2
        }
        for skill in sorted(changed):
            head_files = tree("HEAD", skill)
            base_files = tree(base, skill)
            skill_md = f"{SKILLS}/{skill}/SKILL.md"
            if skill_md not in head_files or skill_md not in base_files:
                continue  # removed, or new (already checked above)
            same = {p: without_bookkeeping(t) for p, t in head_files.items()} == {
                p: without_bookkeeping(t) for p, t in base_files.items()
            }
            try:
                old = read_version(base_files[skill_md])
                new = read_version(head_files[skill_md])
                if new is None or old is None:
                    continue  # unversioned before: any valid version will do
                if old is not None and parse(new) < parse(old):
                    errors.append(f"{skill}: version went down, {old} -> {new}")
                elif not same and parse(new) <= parse(old):
                    errors.append(
                        f"{skill}: changed but still at {new}. "
                        f"Run: scripts/skills.py bump {skill} <major|minor|patch>"
                    )
            except ValueError:
                continue  # reported above

    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"{len(skill_names())} skills checked, all versioned.")
    return 0


def release_notes(skill: str, version: str, description: str | None) -> str:
    prefix = f"{skill}/v"
    earlier = []
    for tag in git("tag", "--list", f"{prefix}*").split():
        try:
            if parse(tag[len(prefix):]) < parse(version):
                earlier.append(tag)
        except ValueError:
            continue
    earlier.sort(key=lambda t: parse(t[len(prefix):]))

    notes = []
    if description:
        notes += [description, ""]
    if earlier:
        log = git(
            "log", "--no-merges", "--format=- %s (%h)",
            f"{earlier[-1]}..HEAD", "--", f"{SKILLS}/{skill}",
        ).strip()
        notes += [f"## Changes since {earlier[-1]}", "", log or "- No file changes."]
    else:
        notes += ["First versioned release."]
    notes += ["", f"Install: unzip `{skill}-{version}.zip` into your agent's skills directory."]
    return "\n".join(notes) + "\n"


def package(skill: str, dest: Path) -> None:
    """Zip the tracked files of a skill under a top-level <skill>/ directory."""
    files = git("ls-files", "--", f"{SKILLS}/{skill}").splitlines()
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(files):
            info = zipfile.ZipInfo(path[len(SKILLS) + 1 :], date_time=(1980, 1, 1, 0, 0, 0))
            mode = 0o755 if os.access(ROOT / path, os.X_OK) else 0o644
            info.external_attr = (0o100000 | mode) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, (ROOT / path).read_bytes())


def cmd_release(args: argparse.Namespace) -> int:
    if cmd_check(argparse.Namespace(base=None)) != 0:
        return 1
    existing = set(git("tag", "--list").split())
    target = git("rev-parse", "HEAD").strip()
    released = 0

    with tempfile.TemporaryDirectory() as tmp:
        for skill in skill_names():
            text = (ROOT / SKILLS / skill / "SKILL.md").read_text()
            version = read_version(text)
            tag = tag_for(skill, version)
            if tag in existing:
                continue
            notes = release_notes(skill, version, read_field(text, "description"))
            asset = Path(tmp) / f"{skill}-{version}.zip"
            package(skill, asset)
            released += 1
            if args.dry_run:
                print(f"would release {tag}\n{notes}")
                continue
            notes_file = Path(tmp) / f"{skill}.md"
            notes_file.write_text(notes)
            subprocess.run(
                [
                    "gh", "release", "create", tag, str(asset),
                    "--title", f"{skill} v{version}",
                    "--notes-file", str(notes_file),
                    "--target", target,
                    "--latest=false",
                ],
                cwd=ROOT, check=True,
            )
            print(f"released {tag}")

    if released == 0:
        print("Nothing to release: every skill's version is already tagged.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    bump = sub.add_parser("bump", help="raise a skill's version")
    bump.add_argument("skill")
    bump.add_argument("part", choices=["major", "minor", "patch"])
    bump.set_defaults(func=cmd_bump)

    check = sub.add_parser("check", help="check skill versions")
    check.add_argument("--base", help="fail if a skill changed since this rev without a bump")
    check.set_defaults(func=cmd_check)

    release = sub.add_parser("release", help="tag and release new skill versions")
    release.add_argument("--dry-run", action="store_true")
    release.set_defaults(func=cmd_release)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
