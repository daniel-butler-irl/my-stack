---
name: gates
description: "Recommend quality gates for a repo only when it shows a signal for them, then set up each gate the user approves: a ratcheting gate script, a pre-commit hook, a CI job and agent hooks. Use when the user asks for gates, hooks or a CRAP, duplication, mutation, leftovers or comment check; when `correct` or `code-review` suggests a gate; or when the repo has `scripts/gates` but this harness has no hook calling it."
---

# Gates

A repo starts with no gates. Recommend one only when the repo shows a signal for it, enforce it only once the user approves it, and take it out when it stops paying off. A small script doesn't need a CRAP score.

If `scripts/gates` already exists and this harness has no hook calling it, skip to **Agent hooks** and wire up the hooks the repo already has. Nothing else needs approval then.

## 1. Recommend

Read the repo before recommending anything: its size and age (`git log`), how many people commit to it, its languages, its test suite, any hook manager and CI it has, and the agent instruction files. Then weigh the signals.

| For | Against |
| --- | --- |
| **G1** the same mistake keeps coming back (`correct` sent you) | **S1** a small script or a single file |
| **G2** a long-lived, growing codebase | **S2** throwaway or a prototype |
| **G3** `code-review` keeps flagging the same smell (it sent you) | **S3** no test suite (CRAP and mutation have nothing to measure) |
| **G4** the user asks | **S4** one author, rarely changed |
| | **S5** a language the tools don't support |

Each gate pays off for its own reason. Recommend each one separately:

| Gate | Pays off when |
| --- | --- |
| **crap** | functions keep growing branches |
| **dry** | several people or agents work in parallel |
| **mutation** | tests carry real risk: money, data, auth |
| **leftovers** | debug code, untracked TODOs or temporary comments reach commits |
| **weakened** | agents skip or delete tests, add suppressions, or lower thresholds to get green; not on by default |
| **comments** | agents write comments outside the keep list |
| **behaviour guards** | agents keep breaking a repo rule: editing generated or vendored code, skipping hooks, pushing to the main branch |

Give the user one line per gate: recommend or not, the signals behind it, and where it would run (see **Placement**). Then wait. A gate the user declines changes nothing in the repo.

## 2. Placement

Agent hooks check what the agent does. Git checks what the code is. CI runs what's slow or must never be skipped.

| Where | Good at | Gates |
| --- | --- | --- |
| PreToolUse | blocking an action before it happens | behaviour guards |
| PostToolUse | instant feedback on one edited file | comments; format, lint or typecheck the file |
| Stop | "you're not done yet" | the gates ran on the changed files and passed |
| pre-commit | code state, for agents and people | crap, dry, leftovers, lint |
| CI | slow checks that can't be skipped | mutation, and every gate on the full change |

If a person committing should face the check too, it goes in git. Most harnesses fail open when a hook crashes or times out, so CI is what really enforces.

## 3. Set up what was approved

### The gate script

Copy [`template/gates`](template/gates) to `scripts/gates`, and copy only the approved adapters from [`template/gates.d/`](template/gates.d/) to `scripts/gates.d/`. Read the header of `template/gates` for its contract: `--changed`, `--only`, `--base`, adapters printing `key<TAB>score`, and exit 2 when a gate blocks.

- **Thresholds.** Existing code ratchets against `main`: a score can't get worse. New code has fixed thresholds: CRAP under 10, duplication under 0.8. Set `GATES_THRESHOLDS` only when the user picks other numbers.
- **Tools.** For Clojure, Java, Go, TS/JS, Rust and Python, use Uncle Bob's [crapper](https://github.com/unclebob/crapper), [dryer](https://github.com/unclebob/dryer) and [mutator](https://github.com/unclebob/mutator), which the shipped adapters already call. mutator needs crapper checked out next to it. Point the adapters at the checkouts with `CRAPPER`, `DRYER` and `MUTATOR`. For other languages, use the tools the repo already has, then established ones (StrykerJS, mutmut, jscpd, a linter's complexity rule plus coverage), and write an adapter that prints the same `key<TAB>score` lines.
- **Leftovers.** The shipped adapter covers TODOs that don't name an issue, temporary comments and debug calls. When the repo's linter can flag commented-out code, unused imports or deprecated APIs, add an adapter that turns its findings on changed files into `key<TAB>1` lines.
- **Weakened.** Off by default; enable it by copying `template/gates.d/weakened`. It flags added test skips and checker suppressions, deleted test files, assertions removed from a test file that stays, and lowered threshold keys such as `fail_under` or `max-warnings`. It reads diff lines, not syntax, so expect false positives: consolidating tests into a parameterized one drops assertion lines, `.only(` or `.skip(` can belong to a non-test API, and a deleted fixture under a test directory counts as a deleted test file. A line that names an issue, as in `(#42)`, passes. A custom adapter gets deleted files in `GATES_DELETED` and runs when nothing but deletions changed, so it must print nothing when it has no files and nothing deleted to look at.
- **Comments.** Copy [`template/check-comments`](template/check-comments) to `scripts/check-comments`. It's a PostToolUse check, not a `gates.d` adapter.

Run `scripts/gates --changed` once by hand. Any gate that blocks on the current code is a calibration problem: fix the adapter or the threshold with the user before enforcing it. Then prove each gate fails on a known violation and passes on a clean control, not only that it passes.

### Pre-commit

If the repo already uses a hook manager (husky, lefthook, pre-commit, simple-git-hooks), add the hook there. Otherwise write `.githooks/pre-commit` to run `scripts/gates --changed --only <fast gates>`, run `git config core.hooksPath .githooks`, and add that one setup command to the README's setup steps, since every clone needs it.

### CI

Add a job on pull requests that fetches full history and runs `scripts/gates --changed --base origin/<base branch>` with every gate, mutation included.

### Agent hooks

Set them up for the harness you're running in, the way that harness configures hooks. Each hook is a shell command that reads the harness's event and exits 2 to block, with the reason on stderr.

- **PreToolUse:** block each approved behaviour guard. Typical guards: edits under vendored or generated paths, `--no-verify`, a push to the main branch.
- **PostToolUse:** after each edit, run `scripts/check-comments <edited file>` and any fast per-file format, lint or typecheck. Pass the result back to the agent.
- **Stop:** block finishing while `scripts/gates --changed` hasn't passed on the current changes, plus any repo-wide check the repo relies on (a changelog or consistency script).

Prefer one small script in the repo that turns the harness's event into these calls, tested like any other code, over logic inlined in a config file. Then add a line to `AGENTS.md` (or the repo's agent instruction file) naming the hooks and their script, and saying that an agent in another harness wires up the same hooks the first time it works there.

If this harness has no shell hooks, or can't block on Stop, say so. Git and CI carry those gates in this harness.

## 4. Take a gate out

When a gate keeps blocking changes the user accepts anyway, or its signal is gone, suggest removing it: its adapter, its line in the pre-commit hook and CI job, and any agent hook only it used. Removing it waits for the user's yes, the same as adding it.
