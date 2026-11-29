#!/usr/bin/env python3
"""Reads a hook event as JSON on stdin and exits 2 to block.

  guard.py pre-tool   block edits under vendor/ (except vendor/SOURCES.md), --no-verify, and pushes to main
  guard.py post-tool  report comments an edit added outside the keep list
  guard.py stop       block the first attempt to finish while `release.py check-skills --base main` fails
"""

import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SEPARATORS = {"&&", "||", ";", "|", "&", ";;", "|&", "(", ")"}
GLOBAL_OPTIONS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}
COMMIT_FLAGS_WITH_VALUE = set("mFcCt")
HEREDOC = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?")


def git(cwd: Path, *args: str) -> str | None:
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None


def repo_root(cwd: Path) -> Path | None:
    top = git(cwd, "rev-parse", "--show-toplevel")
    return Path(top).resolve() if top else None


def under_vendor(path: str, cwd: Path) -> bool:
    root = repo_root(cwd) or cwd
    target = (cwd / path).resolve()
    return target.is_relative_to(root / "vendor") and target != root / "vendor" / "SOURCES.md"


def without_heredocs(command: str) -> str:
    lines, terminator = [], None
    for line in command.splitlines():
        if terminator is not None:
            if line.strip() == terminator:
                terminator = None
            continue
        match = HEREDOC.search(line)
        if match:
            terminator = match.group(1)
        lines.append(line[:-1] if line.endswith("\\") else line + " ;")
    return " ".join(lines)


def git_commands(command: str) -> list[list[str]]:
    command = without_heredocs(command)
    lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    try:
        tokens = list(lexer)
    except ValueError:
        tokens = command.split()
    commands, current = [], []
    for token in tokens + [";"]:
        if token in SEPARATORS:
            if len(current) > 1 and current[0] == "git":
                commands.append(without_global_options(current[1:]))
            current = []
        else:
            current.append(token)
    return [args for args in commands if args]


def without_global_options(args: list[str]) -> list[str]:
    while args and args[0].startswith("-"):
        args = args[2:] if args[0] in GLOBAL_OPTIONS_WITH_VALUE else args[1:]
    return args


def skips_commit_hooks(args: list[str]) -> bool:
    for arg in args[1:]:
        if not re.fullmatch(r"-[A-Za-z]+", arg):
            continue
        for flag in arg[1:]:
            if flag == "n":
                return True
            if flag in COMMIT_FLAGS_WITH_VALUE:
                break
    return False


def pushes_to_main(args: list[str], cwd: Path) -> bool:
    positional = [a for a in args[1:] if not a.startswith("-")]
    refspecs = positional[1:]
    destinations = [spec.lstrip("+").rsplit(":", 1)[-1] for spec in refspecs] or ["HEAD"]
    if any(dest in {"HEAD", "@"} for dest in destinations):
        destinations.append(git(cwd, "symbolic-ref", "--short", "HEAD"))
    return any(dest in {"main", "refs/heads/main"} for dest in destinations)


def bash_block_reason(command: str, cwd: Path) -> str | None:
    for args in git_commands(command):
        verb = args[0]
        if "--no-verify" in args or (verb == "commit" and skips_commit_hooks(args)):
            return "Hooks can't be skipped here: fix what the hook reports instead of using --no-verify."
        if verb == "push" and pushes_to_main(args, cwd):
            return "Pushing to main waits for the owner: push a branch and open a pull request."
    return None


def pre_tool(event: dict) -> str | None:
    cwd = Path(event.get("cwd") or ".").resolve()
    tool = event.get("tool_name")
    tool_input = event.get("tool_input") or {}
    if tool in EDIT_TOOLS:
        path = tool_input.get("file_path") or tool_input.get("notebook_path")
        if path and under_vendor(path, cwd):
            return "vendor/ changes only through `git subtree add/pull --squash` (see AGENTS.md)."
    if tool == "Bash":
        return bash_block_reason(tool_input.get("command", ""), cwd)
    return None


def post_tool(event: dict) -> str | None:
    cwd = Path(event.get("cwd") or ".").resolve()
    tool_input = event.get("tool_input") or {}
    path = tool_input.get("file_path") or tool_input.get("notebook_path")
    root = repo_root(cwd)
    if event.get("tool_name") not in EDIT_TOOLS or not path or root is None:
        return None
    target = (cwd / path).resolve()
    if not target.is_relative_to(root):
        return None
    result = subprocess.run(
        ["sh", "skills/gates/template/check-comments", str(target.relative_to(root))],
        cwd=root,
        capture_output=True,
        text=True,
    )
    return result.stderr if result.returncode == 2 else None


def stop(event: dict) -> str | None:
    root = repo_root(Path(event.get("cwd") or ".").resolve())
    if root is None or event.get("stop_hook_active"):
        return None
    result = subprocess.run(
        [sys.executable, "scripts/release.py", "check-skills", "--base", "main"],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        return None
    return f"Not done yet: check-skills failed.\n{result.stdout}{result.stderr}"


def main() -> int:
    modes = {"pre-tool": pre_tool, "post-tool": post_tool, "stop": stop}
    if len(sys.argv) != 2 or sys.argv[1] not in modes:
        print(__doc__, file=sys.stderr)
        return 1
    try:
        event = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        return 0
    if not isinstance(event, dict):
        return 0
    reason = modes[sys.argv[1]](event)
    if reason:
        print(reason, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
