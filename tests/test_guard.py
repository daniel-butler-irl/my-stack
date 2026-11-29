import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "scripts" / "guard.py"


def git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


def make_repo(root: Path, branch: str, release_exit: int = 0) -> None:
    git(root, "init", "-q", "-b", branch)
    (root / "scripts").mkdir()
    (root / "scripts" / "release.py").write_text(
        f"import sys\nprint('check-skills says {release_exit}', file=sys.stderr)\nsys.exit({release_exit})\n"
    )


def run_guard(mode: str, event: object) -> subprocess.CompletedProcess:
    stdin = event if isinstance(event, str) else json.dumps(event)
    return subprocess.run(
        [sys.executable, str(GUARD), mode], input=stdin, capture_output=True, text=True
    )


class PreTool(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name).resolve()
        make_repo(self.repo, "feature")

    def tearDown(self):
        self.tmp.cleanup()

    def edit(self, tool: str, path: str, key: str = "file_path") -> dict:
        return {"tool_name": tool, "tool_input": {key: path}, "cwd": str(self.repo)}

    def bash(self, command: str) -> dict:
        return {"tool_name": "Bash", "tool_input": {"command": command}, "cwd": str(self.repo)}

    def test_cases(self):
        vendor_file = str(self.repo / "vendor" / "x" / "SKILL.md")
        cases = [
            ("edit under vendor", self.edit("Edit", vendor_file), 2),
            ("write under vendor, relative path", self.edit("Write", "vendor/x/new.md"), 2),
            ("notebook under vendor", self.edit("NotebookEdit", vendor_file, "notebook_path"), 2),
            ("edit vendor/SOURCES.md", self.edit("Edit", str(self.repo / "vendor" / "SOURCES.md")), 0),
            ("write vendor/SOURCES.md, relative path", self.edit("Write", "vendor/SOURCES.md"), 0),
            ("edit another file in a vendored source", self.edit("Edit", "vendor/addyosmani/README.md"), 2),
            ("edit outside vendor", self.edit("Edit", str(self.repo / "skills" / "a.md")), 0),
            ("file named like vendor", self.edit("Edit", str(self.repo / "vendors.md")), 0),
            ("commit with --no-verify", self.bash("git commit --no-verify -m x"), 2),
            ("commit with -n", self.bash("git add . && git commit -n -m x"), 2),
            ("push with --no-verify", self.bash("git push --no-verify origin feature"), 2),
            ("plain commit", self.bash("git commit -m 'no verify needed'"), 0),
            (
                "flag named in a heredoc message",
                self.bash("git commit -F - <<'EOF'\nblocks --no-verify and git push origin main\nEOF\ngit log -1"),
                0,
            ),
            ("--no-verify after a heredoc", self.bash("cat <<EOF\nx\nEOF\ngit push --no-verify"), 2),
            ("push to main", self.bash("git push origin main"), 2),
            ("push a branch onto main", self.bash("git push -u origin HEAD:main"), 2),
            ("push to refs/heads/main", self.bash("git push origin feature:refs/heads/main"), 2),
            ("push to main then another command", self.bash("git push origin main; echo hi"), 2),
            ("push to main with no spaces around &&", self.bash("git commit -m x&&git push origin main"), 2),
            ("push to main in the background", self.bash("git push origin main&"), 2),
            ("push to main with -C", self.bash("git -C . push origin main"), 2),
            ("combined short flags with n", self.bash("git commit -nm x"), 2),
            ("combined short flags, n is the message", self.bash("git commit -mn"), 0),
            ("message mentions the flag", self.bash("git commit -m 'fix --no-verify docs'"), 0),
            ("push to another branch", self.bash("git push -u origin feature"), 0),
            ("push a branch called main-fix", self.bash("git push origin main-fix"), 0),
            ("bare push from a feature branch", self.bash("git push"), 0),
            ("dry-run push -n is not --no-verify", self.bash("git push -n origin feature"), 0),
            ("unrelated command", self.bash("ls vendor/"), 0),
            ("other tool", {"tool_name": "Read", "tool_input": {"file_path": vendor_file}}, 0),
            ("empty input", "", 0),
            ("malformed input", "{not json", 0),
        ]
        for name, event, expected in cases:
            with self.subTest(name):
                result = run_guard("pre-tool", event)
                self.assertEqual(result.returncode, expected, result.stderr)
                if expected == 2:
                    self.assertTrue(result.stderr.strip())

    def test_push_from_main_without_naming_it_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            make_repo(repo, "main")
            for command in ["git push", "git push origin HEAD", "git push -u origin @"]:
                with self.subTest(command):
                    event = {"tool_name": "Bash", "tool_input": {"command": command}, "cwd": str(repo)}
                    self.assertEqual(run_guard("pre-tool", event).returncode, 2)


class PostTool(unittest.TestCase):
    def test_cases(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            make_repo(repo, "feature")
            check = repo / "skills" / "gates" / "template"
            check.mkdir(parents=True)
            (check / "check-comments").write_text(
                '#!/bin/sh\ncase $1 in *bad*) echo "$1:1: # flagged" >&2; exit 2 ;; esac\n'
            )
            cases = [
                ("edit adds a stray comment", "Edit", str(repo / "bad.py"), 2),
                ("clean edit", "Write", str(repo / "good.py"), 0),
                ("relative path", "Edit", "bad.py", 2),
                ("not an edit", "Read", str(repo / "bad.py"), 0),
                ("file outside the repo", "Edit", "/tmp/elsewhere/bad.py", 0),
            ]
            for name, tool, path, expected in cases:
                with self.subTest(name):
                    event = {"tool_name": tool, "tool_input": {"file_path": path}, "cwd": str(repo)}
                    result = run_guard("post-tool", event)
                    self.assertEqual(result.returncode, expected, result.stderr)
                    if expected == 2:
                        self.assertIn("bad.py:1: # flagged", result.stderr)


class Stop(unittest.TestCase):
    def test_cases(self):
        for name, release_exit, expected in [
            ("check-skills passes", 0, 0),
            ("check-skills fails", 1, 2),
        ]:
            with self.subTest(name), tempfile.TemporaryDirectory() as tmp:
                repo = Path(tmp).resolve()
                make_repo(repo, "feature", release_exit)
                result = run_guard("stop", {"cwd": str(repo)})
                self.assertEqual(result.returncode, expected, result.stderr)
                if expected == 2:
                    self.assertIn("check-skills says 1", result.stderr)

    def test_second_stop_attempt_is_allowed_so_the_hook_cannot_loop(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            make_repo(repo, "feature", 1)
            result = run_guard("stop", {"cwd": str(repo), "stop_hook_active": True})
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_outside_a_git_repo_allows_stop(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(run_guard("stop", {"cwd": tmp}).returncode, 0)


if __name__ == "__main__":
    unittest.main()
