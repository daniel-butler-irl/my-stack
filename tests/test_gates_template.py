import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "skills" / "gates" / "template"

SCORES_ADAPTER = """#!/bin/sh
for f in "$@"; do
  grep -h '^score ' "$f" 2>/dev/null | while read -r _ key value; do
    printf '%s\\t%s\\n' "$key" "$value"
  done
done
"""


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def executable(path: Path, text: str) -> None:
    path.write_text(text)
    path.chmod(path.stat().st_mode | stat.S_IXUSR)


class GateRepo:
    def __init__(self, root: Path, main_text: str = "score parse 5\n"):
        self.root = root
        git(root, "init", "-q", "-b", "main")
        git(root, "config", "user.email", "t@example.com")
        git(root, "config", "user.name", "t")
        git(root, "config", "commit.gpgsign", "false")
        (root / "app.txt").write_text(main_text)
        git(root, "add", ".")
        git(root, "commit", "-q", "-m", "main")
        git(root, "checkout", "-q", "-b", "feature")
        scripts = root / "scripts"
        scripts.mkdir()
        shutil.copy(TEMPLATE / "gates", scripts / "gates")
        (scripts / "gates").chmod(0o755)
        (scripts / "gates.d").mkdir()

    def adapter(self, name: str, text: str = SCORES_ADAPTER) -> None:
        executable(self.root / "scripts" / "gates.d" / name, text)

    def run(self, *args: str, env: dict | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["sh", "scripts/gates", *args],
            cwd=self.root,
            capture_output=True,
            text=True,
            env={**os.environ, **(env or {})},
        )


class Ratchet(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = GateRepo(Path(self.tmp.name).resolve())
        self.repo.adapter("crap")

    def tearDown(self):
        self.tmp.cleanup()

    def test_cases(self):
        cases = [
            ("score got better", "score parse 3\n", 0, "better"),
            ("score stayed the same", "score parse 5\n# touched\n", 0, "same"),
            ("score got worse", "score parse 7\n", 2, "worse"),
            ("new function under the threshold", "score parse 5\nscore apply 9\n", 0, "under 10"),
            ("new function at the threshold", "score parse 5\nscore apply 10\n", 2, "over 10"),
        ]
        for name, text, expected, word in cases:
            with self.subTest(name):
                (self.repo.root / "app.txt").write_text(text)
                result = self.repo.run("--changed")
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                self.assertIn(word, result.stdout)

    def test_untracked_new_file_is_checked(self):
        (self.repo.root / "new.txt").write_text("score fresh 12\n")
        result = self.repo.run("--changed")
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("fresh", result.stdout)

    def test_non_ascii_file_name_is_checked(self):
        (self.repo.root / "\u00e9t\u00e9.txt").write_text("score fresh 12\n")
        result = self.repo.run("--changed")
        self.assertEqual(result.returncode, 2, result.stdout)

    def test_nothing_changed_passes(self):
        result = self.repo.run("--changed")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("nothing changed", result.stdout)

    def test_committed_change_on_branch_is_checked(self):
        (self.repo.root / "app.txt").write_text("score parse 8\n")
        git(self.repo.root, "commit", "-qam", "worse")
        self.assertEqual(self.repo.run("--changed").returncode, 2)

    def test_threshold_override(self):
        (self.repo.root / "app.txt").write_text("score parse 5\nscore apply 9\n")
        result = self.repo.run("--changed", env={"GATES_THRESHOLDS": "crap=8"})
        self.assertEqual(result.returncode, 2, result.stdout)

    def test_existing_score_over_the_threshold_only_ratchets(self):
        (self.repo.root / "app.txt").write_text("score parse 5\n# touched\n")
        result = self.repo.run("--changed", env={"GATES_THRESHOLDS": "crap=4"})
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_worktree_is_cleaned_up(self):
        (self.repo.root / "app.txt").write_text("score parse 3\n")
        self.repo.run("--changed")
        self.assertEqual(git(self.repo.root, "worktree", "list").count("\n"), 1)


class Selection(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = GateRepo(Path(self.tmp.name).resolve())
        self.repo.adapter("crap")
        self.repo.adapter("mutation")
        (self.repo.root / "app.txt").write_text("score parse 5\nscore apply 3\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_only_runs_the_named_gates(self):
        result = self.repo.run("--changed", "--only", "crap")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertNotIn("mutation", result.stdout)

    def test_all_gates_run_by_default(self):
        result = self.repo.run("--changed")
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("mutation", result.stdout)

    def test_unknown_gate_is_a_usage_error(self):
        self.assertEqual(self.repo.run("--only", "nope").returncode, 1)

    def test_adapter_that_crashes_blocks(self):
        self.repo.adapter("crap", "#!/bin/sh\necho boom >&2\nexit 3\n")
        result = self.repo.run("--changed", "--only", "crap")
        self.assertEqual(result.returncode, 2)
        self.assertIn("failed to run", result.stdout)


class Leftovers(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = GateRepo(Path(self.tmp.name).resolve(), "x = 1  # TODO old, untracked\n")
        shutil.copy(TEMPLATE / "gates.d" / "leftovers", self.repo.root / "scripts" / "gates.d" / "leftovers")

    def tearDown(self):
        self.tmp.cleanup()

    def test_cases(self):
        old = "x = 1  # TODO old, untracked\n"
        cases = [
            ("clean addition", old + "y = 2\n", 0),
            ("old leftover left alone", old, 0),
            ("new untracked TODO", old + "# TODO fix later\n", 2),
            ("new FIXME", old + "// FIXME\n", 2),
            ("TODO tracked in an issue", old + "# TODO(#42) tracked\n", 0),
            ("debug print", old + "console.log('here')\n", 2),
            ("python breakpoint", old + "breakpoint()\n", 2),
            ("temporary comment", old + "// testing\n", 2),
            ("word that contains HACK", old + "hacker = 'HACKER'\n", 0),
            ("added line starting with ++", old + "++i  # FIXME\n", 2),
        ]
        for name, text, expected in cases:
            with self.subTest(name):
                (self.repo.root / "app.txt").write_text(text)
                result = self.repo.run("--changed")
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)


class CommentCheck(unittest.TestCase):
    COMMITTED = {
        "app.py": "#!/usr/bin/env python3\n# Copyright 2026 Owner\n\nimport os\n\n# an old comment\nx = 1\n",
        "app.ts": "export const x = 1;\n",
        "query.sql": "select 1;\n",
        "README.md": "# Title\n",
        "t.c": "int x;\n",
    }

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.email", "t@example.com")
        git(self.root, "config", "user.name", "t")
        git(self.root, "config", "commit.gpgsign", "false")
        for name, text in self.COMMITTED.items():
            (self.root / name).write_text(text)
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "main")

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, *paths: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["sh", str(TEMPLATE / "check-comments"), *paths], cwd=self.root, capture_output=True, text=True
        )

    def test_added_lines(self):
        py, ts = self.COMMITTED["app.py"], self.COMMITTED["app.ts"]
        cases = [
            ("python full-line comment", "app.py", py + "# explain the next line\ny = 2\n", 2),
            ("python trailing comment", "app.py", py + "y = 2  # two\n", 2),
            ("python lint suppression", "app.py", py + "import sys  # noqa: F401\n", 0),
            ("python comment with a URL", "app.py", py + "# see https://example.com/spec\n", 0),
            ("python comment with an issue link", "app.py", py + "# works around https://github.com/o/r/issues/123\n", 0),
            ("python comment with a bare number", "app.py", py + "# step #2\n", 2),
            ("hash inside a multi-line docstring", "app.py", py + 'def f():\n    """Contract.\n\n    see # here\n    """\n', 0),
            ("c line starting with a pointer", "t.c", "int x;\n*p = 1; // hi\n", 2),
            ("python hash inside a string", "app.py", py + "s = 'a # b'\nt = \"it's # here\"\n", 0),
            ("python docstring", "app.py", py + 'def f():\n    """Public contract."""\n', 0),
            ("old comment left alone", "app.py", py + "z = 3\n", 0),
            ("ts line comment", "app.ts", ts + "// explain\n", 2),
            ("ts block comment", "app.ts", ts + "/* explain */\n", 2),
            ("ts doc comment", "app.ts", ts + "/** Public contract. */\nexport function f() {}\n", 0),
            ("ts triple-slash", "app.ts", ts + "/// <reference types=\"node\" />\n", 0),
            ("ts url in a string", "app.ts", ts + 'const u = "http://x.test//y";\n', 0),
            ("ts eslint suppression", "app.ts", ts + "// eslint-disable-next-line no-console\n", 0),
            ("sql comment", "query.sql", "select 1;\n-- explain\n", 2),
            ("markdown is not checked", "README.md", "# Title\n<!-- note -->\n", 0),
        ]
        for name, path, text, expected in cases:
            with self.subTest(name):
                git(self.root, "checkout", "-q", "--", ".")
                (self.root / path).write_text(text)
                result = self.check(path)
                self.assertEqual(result.returncode, expected, result.stderr)
                if expected == 2:
                    self.assertIn(f"{path}:", result.stderr)

    def test_new_file_header_is_kept_but_body_comments_are_not(self):
        (self.root / "new.py").write_text("# SPDX-License-Identifier: MIT\n\nx = 1\n# body comment\n")
        result = self.check("new.py")
        self.assertEqual(result.returncode, 2)
        self.assertIn("new.py:4:", result.stderr)
        self.assertNotIn("SPDX", result.stderr)

    def test_new_file_leading_comment_that_is_not_legal_is_flagged(self):
        (self.root / "helper.py").write_text("# helper module for parsing\n\nx = 1\n")
        self.assertEqual(self.check("helper.py").returncode, 2)

    def test_repo_without_commits_checks_whole_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            git(root, "init", "-q")
            (root / "new.py").write_text("x = 1\n# stray\n")
            result = subprocess.run(
                ["sh", str(TEMPLATE / "check-comments"), "new.py"], cwd=root, capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("fatal", result.stderr)

    def test_no_arguments_checks_every_uncommitted_file(self):
        (self.root / "app.ts").write_text(self.COMMITTED["app.ts"] + "// explain\n")
        self.assertEqual(self.check().returncode, 2)

    def test_missing_file_passes(self):
        self.assertEqual(self.check("gone.py").returncode, 0)


class UncleBobAdapters(unittest.TestCase):
    TOOLS = {
        "crapper": """#!/bin/sh
mkdir -p .metrics
cat > .metrics/crap.edn <<'EOF'
{:entries [{:name "place" :namespace "demo.Board" :complexity 3 :coverage 75.0 :crap 3.1}
           {:name "hide" :namespace "demo.Board" :complexity 1 :coverage nil :crap nil}]}
EOF
""",
        "dryer": """#!/bin/sh
mkdir -p .metrics
echo "$@" > .metrics/dryer-args
cat > .metrics/dry.edn <<'EOF'
{:candidates
 [{:score 0.890909090909
   :language "python"
   :left {:file "src/invoice.py", :start-line 3, :end-line 13}
   :right {:file "src/receipt.py", :start-line 3, :end-line 14}}]}
EOF
""",
        "mutator": """#!/bin/sh
mkdir -p .metrics/mutate
cat > .metrics/mutate/demo.board.Board.edn <<'EOF'
{:version 1
 :source "src/a.py"
 :namespace "demo.board.Board"
 :outcomes {"[\\"src/a.py\\",\\"demo.board.Board\\",\\"defn/place\\",10,11,\\">\\",\\">=\\"]" :survived}
 :forms [{:id "defn/place" :kind "defn" :killed 1 :survived 2 :sites 3}
         {:id "defn-/_hide" :kind "defn-" :killed 0 :survived 0 :sites 1}]}
EOF
cat > .metrics/mutate/old.edn <<'EOF'
{:version 1 :source "src/other.py" :namespace "old" :forms [{:id "defn/stale" :survived 4}]}
EOF
exit 3
""",
    }

    def test_adapters_turn_snapshots_into_scores(self):
        expected = {
            "crap": "demo.Board/place\t3.1\n",
            "dry": "src/invoice.py ~ src/receipt.py\t0.890909090909\n",
            "mutation": "demo.board.Board/defn/place\t2\ndemo.board.Board/defn-/_hide\t0\n",
        }
        with tempfile.TemporaryDirectory() as tmp:
            bin_dir = Path(tmp) / "bin"
            bin_dir.mkdir()
            for tool, text in self.TOOLS.items():
                executable(bin_dir / tool, text)
            for gate, output in expected.items():
                with self.subTest(gate):
                    work = Path(tmp) / gate
                    work.mkdir()
                    result = subprocess.run(
                        ["sh", str(TEMPLATE / "gates.d" / gate), "src/a.py"],
                        cwd=work,
                        capture_output=True,
                        text=True,
                        env={**os.environ, "PATH": f"{bin_dir}:{os.environ['PATH']}"},
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout, output)

    def test_dry_passes_the_gate_threshold_to_dryer(self):
        with tempfile.TemporaryDirectory() as tmp:
            bin_dir = Path(tmp) / "bin"
            bin_dir.mkdir()
            executable(bin_dir / "dryer", self.TOOLS["dryer"])
            subprocess.run(
                ["sh", str(TEMPLATE / "gates.d" / "dry"), "src/a.py"],
                cwd=tmp,
                capture_output=True,
                env={**os.environ, "PATH": f"{bin_dir}:{os.environ['PATH']}", "GATES_THRESHOLD": "0.7"},
            )
            self.assertIn("--threshold 0.7", (Path(tmp) / ".metrics" / "dryer-args").read_text())


class Weakened(unittest.TestCase):
    BASE = {
        "app.py": "x = 1\n",
        "legacy.py": "import os  # noqa\n",
        "README.md": "Runs on Python 3.11 with coverage reporting\n",
        "setup.cfg": "fail_under = 90\nmax-warnings 0\nretries = 5\n",
        "tests/test_app.py": "def test_a():\n    assert f() == 1\n    assert g() == 2\n",
        "tests/test_old.py": "def test_b():\n    assert h()\n",
    }
    GONE = None

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = GateRepo(Path(self.tmp.name).resolve())
        self.repo.adapter("crap")
        shutil.copy(TEMPLATE / "gates.d" / "weakened", self.repo.root / "scripts" / "gates.d" / "weakened")
        root = self.repo.root
        (root / "tests").mkdir()
        for name, text in self.BASE.items():
            (root / name).write_text(text)
        git(root, "add", *self.BASE)
        git(root, "commit", "-q", "-m", "base files")
        git(root, "branch", "-f", "main", "HEAD")

    def tearDown(self):
        self.tmp.cleanup()

    def apply(self, edits: dict) -> subprocess.CompletedProcess:
        for name, text in edits.items():
            path = self.repo.root / name
            if text is None:
                path.unlink()
            else:
                path.write_text(text)
        return self.repo.run("--changed", "--only", "weakened")

    def test_added_lines(self):
        skips = [
            "describe.skip('x', f)", "it.skip('x', f)", "xit('x', f)", "xdescribe('x', f)", "it.only('x', f)",
            "@pytest.mark.skip", "pytest.skip('no')", "t.Skip('no')", "#[ignore]", "@Disabled", "@unittest.skip('no')",
        ]
        suppressions = [
            "// @ts-ignore", "// @ts-expect-error", "// @ts-nocheck", "// eslint-disable-next-line", "import os  # noqa",
            "x = f()  # type: ignore", "if x:  # pragma: no cover", "/* istanbul ignore next */", "/* c8 ignore next */",
            "// Stryker disable next-line", "// nosemgrep", "key = 'k'  // gitleaks:allow", "//nolint:errcheck",
        ]
        cases = [(line, 2) for line in skips + suppressions] + [
            ("@ts-ignore (#42)", 0),
            ("@pytest.mark.skip  # (https://example.com/issues/1)", 0),
            ("exit(1)", 0),
            ("skipped = 1", 0),
            ("y = 2", 0),
        ]
        for line, expected in cases:
            with self.subTest(line):
                result = self.apply({"app.py": self.BASE["app.py"] + line + "\n"})
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                git(self.repo.root, "checkout", "-q", "--", "app.py")

    def test_old_suppression_in_an_edited_file_is_left_alone(self):
        result = self.apply({"legacy.py": self.BASE["legacy.py"] + "y = 2\n"})
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_committed_change_is_checked_against_the_merge_base(self):
        (self.repo.root / "app.py").write_text("x = 1\nimport os  # noqa\n")
        git(self.repo.root, "commit", "-qam", "suppress")
        result = self.repo.run("--changed", "--only", "weakened")
        self.assertEqual(result.returncode, 2, result.stdout)

    def test_renames(self):
        cases = [
            ("pure rename of a file holding an old suppression", "legacy.py", "moved.py", None, 0),
            ("pure rename of a test file", "tests/test_old.py", "tests/test_new.py", None, 0),
            ("rename that adds a suppression", "legacy.py", "moved.py", "import os  # noqa\nimport sys  # noqa\n", 2),
        ]
        for name, old, new, text, expected in cases:
            with self.subTest(name):
                git(self.repo.root, "mv", old, new)
                if text is not None:
                    (self.repo.root / new).write_text(text)
                result = self.repo.run("--changed", "--only", "weakened")
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                git(self.repo.root, "reset", "-q", "--hard")

    def test_binary_files_are_skipped(self):
        (self.repo.root / "blob.bin").write_bytes(b"\x00\x01 eslint-disable \x02")
        result = self.repo.run("--changed", "--only", "weakened")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_new_file_is_scanned_whole(self):
        result = self.apply({"tests/test_new.py": "@pytest.mark.skip\ndef test_n():\n    pass\n"})
        self.assertEqual(result.returncode, 2, result.stdout)

    def test_test_file_changes(self):
        two = self.BASE["tests/test_app.py"]
        cases = [
            ("test file deleted", {"tests/test_old.py": None}, 2),
            ("non-test file deleted", {"app.py": None}, 0),
            ("assertion removed", {"tests/test_app.py": "def test_a():\n    assert f() == 1\n"}, 2),
            ("assertion reworded", {"tests/test_app.py": two.replace("g() == 2", "g() == 3")}, 0),
            ("assertion added", {"tests/test_app.py": two + "    assert k()\n"}, 0),
            ("non-assertion line removed", {"tests/test_app.py": "def test_a():\n    assert f() == 1\n    assert g() == 2\n"}, 0),
        ]
        for name, edits, expected in cases:
            with self.subTest(name):
                result = self.apply(edits)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                git(self.repo.root, "checkout", "-q", "--", ".")

    def test_lowered_thresholds(self):
        cases = [
            ("fail_under lowered", "setup.cfg", "fail_under = 80\nmax-warnings 0\nretries = 5\n", 2),
            ("fail_under raised", "setup.cfg", "fail_under = 95\nmax-warnings 0\nretries = 5\n", 0),
            ("max-warnings raised", "setup.cfg", "fail_under = 90\nmax-warnings 10\nretries = 5\n", 2),
            ("unrelated number lowered", "setup.cfg", "fail_under = 90\nmax-warnings 0\nretries = 3\n", 0),
            ("threshold line added", "setup.cfg", "fail_under = 90\nmax-warnings 0\nretries = 5\ncoverageThreshold = 80\n", 0),
            ("prose naming coverage and a version", "README.md", "Runs on Python 3.9 with coverage reporting\n", 0),
        ]
        for name, path, text, expected in cases:
            with self.subTest(name):
                result = self.apply({path: text})
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
                git(self.repo.root, "checkout", "-q", "--", path)

    def test_report_names_the_file_and_line(self):
        result = self.apply({"app.py": "x = 1\nimport os  # noqa\n"})
        self.assertIn("app.py: import os  # noqa", result.stdout)


class Deletions(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = GateRepo(Path(self.tmp.name).resolve())
        root = self.repo.root
        (root / "gone.txt").write_text("bye\n")
        (root / "kept.txt").write_text("hi\n")
        git(root, "add", "gone.txt", "kept.txt")
        git(root, "commit", "-q", "-m", "more")
        git(root, "branch", "-f", "main", "HEAD")
        self.repo.adapter("seen", '#!/bin/sh\necho "args: $*" >&2\nprintf \'%s\\n\' "$@" > .seen\n')
        self.repo.adapter("lists", '#!/bin/sh\nprintf \'%s\\n\' "$GATES_DELETED" > .lists\n')

    def tearDown(self):
        self.tmp.cleanup()

    def test_deletion_only_change_is_not_nothing_changed(self):
        (self.repo.root / "gone.txt").unlink()
        result = self.repo.run("--changed")
        self.assertNotIn("nothing changed", result.stdout)
        self.assertEqual((self.repo.root / ".lists").read_text().strip(), "gone.txt")

    def test_every_adapter_runs_without_files_and_gets_no_arguments(self):
        (self.repo.root / "gone.txt").unlink()
        self.repo.run("--changed")
        self.assertEqual((self.repo.root / ".seen").read_text().strip(), "")

    def test_shipped_adapters_print_nothing_without_files(self):
        for gate in ("crap", "dry", "mutation", "leftovers", "weakened"):
            with self.subTest(gate):
                result = subprocess.run(
                    ["sh", str(TEMPLATE / "gates.d" / gate)],
                    cwd=self.repo.root,
                    capture_output=True,
                    text=True,
                    env={**os.environ, "GATES_DELETED": "", "GATES_BASE": "main"},
                )
                self.assertEqual((result.returncode, result.stdout), (0, ""), result.stderr)

    def test_deleted_files_are_not_passed_as_arguments(self):
        (self.repo.root / "gone.txt").unlink()
        (self.repo.root / "kept.txt").write_text("changed\n")
        self.repo.run("--changed")
        self.assertEqual((self.repo.root / ".seen").read_text().strip(), "kept.txt")


if __name__ == "__main__":
    unittest.main()
