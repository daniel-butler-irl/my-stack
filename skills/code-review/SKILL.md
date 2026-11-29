---
name: code-review
description: "Review the changes since a fixed point (commit, branch, tag, or merge-base) along three axes: Standards (does the code follow this repo's documented coding standards?), Spec (does the code match what the originating issue/spec asked for?) and Comments (does every added comment fit the keep list?). Runs the reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\"."
---
<!-- upstream: vendor/mattpocock/skills/engineering/code-review @ 5863806dd4e15c63174bee4e7515a4256792ecfa -->

Three-axis review of the diff between `HEAD` and a fixed point the user supplies:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?
- **Comments**: does every comment the diff adds fit the keep list?

All three axes run as **parallel sub-agents** so they don't pollute each other's context, then this skill aggregates their findings. Start every sub-agent with a fresh context window.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

### 1. Pin the fixed point

Whatever the user said is the fixed point (a commit SHA, branch name, tag, `main`, `HEAD~5`, etc.). If they didn't specify one, ask for it.

Capture the diff command once: `git diff <fixed-point>...HEAD` (three-dot, so the comparison is against the merge-base). Also note the list of commits via `git log <fixed-point>..HEAD --oneline`.

Before going further, confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the diff is non-empty. A bad ref or empty diff should fail here, not inside the parallel sub-agents. Also confirm the checkout is clean (`git status --short` is empty, untracked files included) and `HEAD` is the ref under review before any sub-agent runs tests or probes, and name that ref in the review. If it isn't clean, review a clean worktree of the ref, or tell the user.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), fetched via the workflow in the tracker doc.
2. A path the user passed as an argument.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. If they say there isn't one, the **Spec** sub-agent will skip and report "no spec available".

### 3. Identify the standards sources

Search the repo for every file that documents how code should be written. When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of code smells (most from Fowler's _Refactoring_, ch.3, plus hygiene and state-writing smells) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.
- **Magic Number**: an unexplained literal. → name it.
- **Unwanted Comment**: a comment that's stale, or isn't one of the kinds worth keeping (legal header, public API doc, behaviour forced by something external, issue or RFC link). → delete it; if it explained our own code, change the code so it doesn't need it.
- **Redundant Test**: a test that checks what another test already checks. → merge or delete it.
- **Dependency Change**: a dependency added or upgraded. → read its changelog, review the lockfile diff, and keep one dependency per change.
- **Missing Error Handling**: a failure that can enter at a seam (I/O, outside input, a call that can fail) and isn't handled. → handle it at that seam.
- **Stale Docs**: a public API or behaviour changed, but its docs or README didn't. → update them in the same change.

Only when the diff writes state (files, a database, a queue, shared memory):

- **Not Idempotent**: running it twice, or again after a crash halfway, ends in a different state. → make the write idempotent or resumable.
- **Shared Mutable State**: two actors can write the same thing. → give each its own, or have one writer the structure enforces.

### 4. Spawn the sub-agents in parallel

Issue all three sub-agent calls together, in the foreground, and aggregate the reports they return. A sub-agent that times out, errors or returns nothing hasn't passed its axis: run it again.

The Standards and Spec prompts also carry this severity scale, pasted in full, and ask for one label on every finding:

```
blocker  the intended case is wrong
should   a real bug callers will hit, within what the change set out to do
nit      everything else: other paths, rare cases, small performance costs,
         extra compatibility, tests or guards the goal doesn't need
```

Label a defect that already existed in the base separately from one the change adds. Zero findings is a valid result.

No sub-agent gets the PR description or the author's conclusions. The commit list is the one exception, and every prompt carries it. Every sub-agent is told to find issues or say none found.

**Standards sub-agent prompt** should include:

- The full diff command and commit list.
- The list of standards-source files you found in step 3, **plus the smell baseline from step 3** pasted in full (the sub-agent has no other access to it).
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline smell you spot: name it and quote the hunk. Distinguish hard violations from judgement calls: documented-standard breaches can be hard, but baseline smells are always judgement calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces. (c) When the repo has a runnable test suite (otherwise say none to run), run one mutation probe in a throwaway worktree or copy, never the user's checkout: invert one condition the diff adds, run the suite, then restore. A mutation that stays green is a `should` finding that names the missing test. Find issues or say none found. Under 400 words."

**Spec sub-agent prompt** should include:

- The diff command and commit list.
- The path or fetched contents of the spec.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding. Find issues or say none found. Under 400 words."

If the spec is missing, skip the Spec sub-agent and note this in the final report.

**Comments sub-agent prompt** should include:

- The diff command and commit list.
- The keep list, pasted in full:

  ```
  keep   legal / license headers
         doc comments that define a public API contract
         behaviour forced by something external we can't change (vendor, platform, protocol)
         issue / RFC links explaining a constraint code can't express
         prettier-ignore; lint suppressions only for pedantic or style-only rules
  cut    everything else: narration, banners, commented-out code, workaround essays
  ```

- The brief: "You didn't write this code; judge its comments as a stranger. Read-only: change nothing. Report every comment the diff adds that isn't on the keep list, quoting it with file:line. When unsure whether a keep item applies, it's cut. Before you accept an external-constraint comment, read the code around it and confirm the constraint is real and outside our code. Mark two kinds of comment specially: (a) one explaining a surprise in our own code is a **refactor flag**: name the symbol and the rename, extraction or type that makes the comment unnecessary, in place of a reworded comment. (b) One claiming a constraint ('do not remove', 'must run first') is an **encode flag**: suggest encoding it as a type, test or lint with the `correct` skill, then deleting the comment. Find issues or say none found. Under 400 words."

### 5. Aggregate

Present the three reports under `## Standards`, `## Spec` and `## Comments` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the axes are deliberately separate (see _Why separate axes_).

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

Then check whether any smell or standard flagged here was flagged before: search recent commit messages and pull request review comments for it (`gh pr list --state merged --limit 20` then `gh pr view <n> --comments`, or the tracker doc's equivalent). If one keeps coming back, add a line suggesting a gate for it through the `gates` skill, with the earlier reviews as the signal (G3). Suggest only; `gates` asks the user before setting anything up.

### 6. Fixing findings

When you, or the skill that ran this one, fix what the review found:

- Keep the change at the size the goal needs. Review loops grow a change one cheap-looking fix at a time. Fix the blockers and shoulds. Decline each nit with a written reason and list it as a follow-up.
- Check each finding and its label against the code yourself. A finding about another path, a rare case or a small cost is a nit, whatever label it came with.
- Prefer the fix that deletes or narrows code over one that adds a lock, cache, helper or option.
- A finding you disagree with gets your evidence (file:line, a test, output), not a fix.
- Review again after fixing, up to 3 rounds in all. Go to 5 only for security, auth, data loss or concurrency, and only while a blocker or should stays open with evidence. Stop early when a round returns only nits.
- Each later round reviews only the code changed since the round before and the findings still open, and marks each open finding resolved or still open.
- Running out of rounds isn't approval. Report what's still open.

## Why separate axes

A change can pass one axis and fail another:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Comments get their own axis because an author defends its own comments. A reviewer that didn't write them, and looks at nothing else, judges them against the keep list instead of the author's reasons.

Reporting the axes separately stops one from masking another.
