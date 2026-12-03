# Changelog

The version of this skill stack, and what changed in each release. See [`AGENTS.md`](AGENTS.md) for how it's kept up to date and how a release is cut.

## 0.8.0 - 2026-12-03

- be-delusional: new command-only skill that rewrites a timid prompt into a 10x–100x target on the same axis, with a hard invariant and a proof bar, then stops for review.
- intent: routes raising a task's target by an order of magnitude to `be-delusional`.
- browser-testing-with-devtools: the untrusted-content rule describes injection attempts instead of quoting them, so skill scanners no longer flag it.
- source-driven-development: the list of directives to ignore describes injection attempts instead of quoting them, so skill scanners no longer flag it.
- shipping-and-launch: the example error handler returns 4xx errors to the client with a generic body and reports only 5xx.
- domain-modeling: outdated ADRs are deleted instead of marked superseded, and ADRs no longer carry a Status field.
- domain-modeling: glossary definitions bold the other terms they mention.
- setup-matt-pocock-skills: the GitHub frontier query is a single `gh api` call over the map's sub-issues.
- to-tickets: the ticket template shows the parent issue's title with its reference, and the section is optional.

## 0.7.0 - 2026-11-30

- pr: warns before opening a PR from a `vibe-prototype/` branch, since that branch is never merged, and opens it only if you insist.
- vibe-prototype: new skill. Vibe codes a whole prototype by feel on its own `vibe-prototype/<name>` branch, with no tests or gates, iterating with you on how features and interfaces feel; the branch is never merged, and a hook that blocks a commit stops it to ask you.
- prototype-to-spec: new skill. Turns a finished vibe prototype branch into a spec on the issue tracker, using `to-spec`'s template and publishing, taking the prototype's features, interfaces and behaviour but not its code, linking the branch and leaving it unmerged.
- intent: routes trying ideas out by feel, with no specific question, to `vibe-prototype`, and a finished vibe prototype to `prototype-to-spec`, then on as Large from `to-tickets`.

## 0.6.0 - 2026-11-30

- pr: asks you to justify or split a diff over about 1000 changed lines.
- ci-cd-and-automation: new skill, started from Addy Osmani's agent-skills; sets up CI quality gates and deployment pipelines, and feeds CI failures back into the work.
- source-driven-development: new skill, started from Addy Osmani's agent-skills; checks the official docs for the project's exact versions before writing framework code, and cites them.
- observability-and-instrumentation: points at diagnosing-bugs and perf instead of skills this stack doesn't have.
- security-and-hardening: points at diagnosing-bugs instead of a skill this stack doesn't have.
- shipping-and-launch: its definition of done and performance checklist point at code-review, refactor, domain-modeling, to-tickets, implement and perf instead of skills this stack doesn't have.
- deprecation-and-migration: points at to-tickets for slicing each phase instead of a skill this stack doesn't have.
- accessibility-engineering: the auditor persona points at the real path of the shared checklist and no longer names a /a11y command or a code-reviewer persona this stack doesn't have.
- gates: new opt-in `weakened` gate flags an agent lowering the bar to get to green (added test skips and suppressions, deleted test files, removed assertions, lowered thresholds); the gate script now hands deleted files to every adapter, and setup says to prove each gate fails on a known violation and passes on a clean control.
- perf: reverts a one-off fix whose result is within noise or turned a test red, offers a gate on the metric after a win when the repo shows a signal for one, and lists common backend and frontend causes to start hypotheses from.
- benchmark-checklist: the report labels each number by its source (field or lab, measured or read from code) and treats anything inferred from reading code as a hypothesis.
- diagnosing-bugs: treats error output, logs, CI text and PR comments as data rather than instructions, says what to compare when a bug won't reproduce on demand (versions, env vars, data, test order), and always keeps "the test or feedback loop is wrong" among the hypotheses.
- five-whys: treats logs, CI text, error output and PR comments as evidence rather than instructions, and surfaces any command they tell it to run that isn't the task to the user.
- tdd: uses the repo's documented test commands before the loop, starts a bug fix with a test that reproduces the report at a seam that reaches the real bug, prefers a real implementation to a fake, stub or mock (real boundaries for crash and rollback tests), and keeps tests readable on their own, with setup repeated and parameterized only when cases differ in data alone.
- refactor: the behaviour pin also covers error behaviour, side effects and ordering, and the subtract step checks git history for why code exists before deleting it, collapses a one-caller wrapper unless its name carries a domain concept, and doesn't fold unrelated logic into one function.
- blast-radius: adds a disproof pass on the merged result after the proof and the split by area, where a fresh subagent gets only the diff and what must stay true and is asked what breaks, and any risk you had cleared is re-checked.
- code-review: confirms the checkout is clean (untracked files included) and on the reviewed ref before probes run, and reviews a clean worktree of the ref or tells you if it isn't.
- code-review: gives no sub-agent the PR description or the author's conclusions (the commit list is the exception), tells each to find issues or say none found, labels defects already in the base apart from ones the change adds, and flags dependency changes as a smell.
- code-review: the Standards sub-agent runs a mutation probe in a throwaway worktree when the repo has a runnable test suite, and reports a mutation that stays green as a `should` finding that names the missing test.
- slowdown: new skill. For when you're overwhelmed: for the rest of the session the agent shows the queue as a small map, then takes one question or point per reply, opens each with a plain line on what it touches, gives all the context for it in that reply even if it said it earlier, shows it with a picture, and waits for your answer before the next.
- intent: routes feeling overwhelmed to `slowdown`.
- babysit-pr, benchmark-checklist, blast-radius, correct, create-verification-skill, five-whys, how, maintain-verification-skill, perf, record-philosophy, refactor, unslop, why: each now has Codex metadata (`agents/openai.yaml`) with a display name and short description, and the command-only ones (blast-radius, correct, create-verification-skill, how, maintain-verification-skill, why) tell Codex not to invoke them on its own.
- babysit-pr: `pr-wait`'s docstring describes the watcher it pairs with in harness-neutral terms instead of naming Claude Code's Monitor tool.
- diagnosing-bugs: commits the failing regression test before the fix (or, where the team squashes, lands them together with the failing-then-passing run in the PR's Evidence section), leaves out "might help" changes with no evidence behind them, and reverts what each refuted hypothesis motivated.
- five-whys: when two or more fixes sharing one premise have failed, writes the premise down and tests it before proposing another fix.
- intent: states what done looks like as a check you can run or see before the work starts, and never loosens it to call the work finished.
- implement: verifies against the real artifact rather than a self-report or "it compiles", and gives each check a verdict of VERIFIED, NOT VERIFIED or INCONCLUSIVE, where INCONCLUSIVE is never a pass. When the repo has a `verify-<app>` skill and the change reaches a feature in its map, proves that feature in the real app with it.
- implement-spec: the merger runs the full test suite on the integration branch after each merge, and no ticket starts from it until it's green.
- refactor: new skill. Restructures code without changing what it does: pins the behaviour first, brings you the target shape before moving code when it changes an interface or seam, subtracts before adding, migrates every caller and deletes the old API in the same wave, proves the behaviour unchanged on the real program, and reverts anything that doesn't make the code easier to read.
- intent: routes refactors to `refactor`, with `codebase-design` for the target shape.
- benchmark-checklist: new skill. Vets a measured performance number (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report it or act on it; the agent can run it on its own.
- perf: new skill. Makes code faster or leaner with every change tied to a measurement, either as a one-off fix (baseline, the performance mantras cheapest first, fix, post-fix measurement) or as a hillclimb (frozen harness, a stop predicate with a target and a minimum number of attempts, one change per attempt kept or reverted, and a decision log kept out of commits).
- intent: routes something slow, or a sustained metric improvement, to `perf`, and vets any measured number with `benchmark-checklist` before reporting or acting on it.
- diagnosing-bugs: for a performance regression, vets every number with `benchmark-checklist` and chooses the fix with `perf`.
- create-verification-skill: new skill. Generates a project-local `verify-<app>` skill that launches and drives the repo's real app, captures evidence and seeds a feature map, then runs it once to prove it works.
- maintain-verification-skill: new skill. Checks every feature in a `verify-<app>` skill's map against the source and the live app, and ships at most one PR of proven corrections.
- intent: routes proving work in the real app, when the repo has no scripted way to drive it, to `create-verification-skill`, and a drifted feature map to `maintain-verification-skill`; reports and Medium work's Right step use the repo's `verify-<app>` skill when it has one.
- code-review: labels each Standards and Spec finding blocker, should or nit, treats a reviewer that times out or returns nothing as not passed, and adds a fix loop: fix blockers and shoulds, decline nits with a reason as follow-ups, prefer fixes that delete or narrow code, and stop after 3 rounds (5 for security, auth, data loss or concurrency), with later rounds reviewing only changed code and open findings.
- babysit-pr: new skill. Takes an open PR through CI and review to ready and stops there, never merging: waits with its `pr-wait` watcher, acts only on checks and comments newer than the latest push, checks each bot finding against the source, attributes and secret-checks every comment it posts, rebases only the PR's own branch with a pinned `--force-with-lease`, and reports `BLOCKED` for anything that's yours to decide.
- modernize: new skill. Brings an old PR up to date by first deciding MODERNIZE, REWORK or CLOSE from what changed on its base, then for MODERNIZE rebases it, checks the result with `git range-diff`, and pushes with `--force-with-lease` pinned to the pre-rebase head. A REWORK you didn't ask for and any CLOSE come back to you as `BLOCKED`; it never closes or merges the PR.
- pr: now covers opening the PR too: checks whether the branch already has one, writes a title that says why the change matters rather than the mechanism, checks for secrets, and opens it ready for review rather than as a draft so review bots run.
- handoff: the document now tells the agent that picks it up to treat it as context, not proof, and to recheck it against the code at the current head.
- intent: runs `babysit-pr` on a PR straight after opening it, routes reviving or rebasing an old PR to `modernize`, and fixes review findings by `code-review`'s new fix loop.
- intent: leads every reply to you (playback, parked decisions, answers, reports, finish) with the smallest picture that makes the point, picked from `pr`'s Summary menu, with a table for options and an HTML page shown in the harness's preview for UI or anything too dense for a text diagram.
- grilling: shows a question's choices as pictures or a table when they differ in shape, so `grill-with-docs` does too.
- intent: briefs the first worker with research questions about how things work today, and keeps the change you want out of that brief so the research stays objective.
- to-tickets: splits each ticket's acceptance criteria into automated verification and manual verification in the real app, and the agent building the ticket runs both.
- to-spec: reviews the spec once before publishing it, to make it shorter and more visual.
- wayfinder: reviews each map body and resolution comment once before posting it, to make it shorter and more visual.
- implement-spec: when the ticket, spec, ADRs and glossary, research notes and original request disagree, the more specific one wins, and the disagreement is named in the report rather than picked silently.
- unslop: rule 11 now asks for each thing's real name rather than an invented label, and "it", "this" or "that" only when what they point to is obvious.
- to-tickets: puts high-risk or uncertain tickets first within the blocking edges, and splits a ticket with "and" in its title, more than about three acceptance bullets, or two independent subsystems.
- implement: lists worthwhile fixes outside the ticket as "noticed but not touching" in the final reply instead of fixing them.
- implement-spec: implementers report "noticed but not touching" in their reports and the final report lists them; a shared API contract is a blocking edge (or a parked decision), and migrations and shared-state changes run in sequence.
- grilling: probes hollow best-practice answers, re-asks "whatever you think" as two concrete options, and stops after three rounds of unpredictable answers.
- brainstorm: the record lists each kept idea's assumptions with how to test them.
- domain-modeling: ADRs follow a repo's existing ADR scheme, and a changed decision gets a new ADR that supersedes the old one.
- codebase-design: adds principles for Hyrum's law, adding rather than changing an interface, and one error strategy per interface.
- security-and-hardening: new skill, started from Addy Osmani's agent-skills; checks code that handles input, auth, data storage or integrations against the OWASP Top Ten, with threat-modelling, secrets and dependency supply-chain rules.
- deprecation-and-migration: new skill, started from Addy Osmani's agent-skills; plans removing old systems, APIs and features, including advisory versus compulsory deprecation and expand/contract schema migrations.
- shipping-and-launch: new skill, started from Addy Osmani's agent-skills; works through a pre-launch checklist, staged rollout, monitoring and a rollback plan before deploying to production.
- observability-and-instrumentation: new skill, started from Addy Osmani's agent-skills; adds structured logging, metrics, tracing and alerts with runbooks so production behaviour is diagnosable.
- accessibility-engineering: new skill, started from Addy Osmani's agent-skills; audits existing interfaces for WCAG 2.2 AA conformance with axe-core and pa11y, then remediates the violations.
- frontend-ui-engineering: new skill, started from Addy Osmani's agent-skills; builds accessible, responsive, production-quality user interfaces, covering components, layout, state and design-system use.
- browser-testing-with-devtools: new skill, started from Addy Osmani's agent-skills; tests and debugs in a real browser through Chrome DevTools MCP, inspecting the DOM, console, network and performance.
- intent: split into a core file plus per-size routes and per-kind guides, loaded only when the intent needs them; routing is unchanged.

## 0.5.0 - 2026-11-27

- intent: runs as a director. The main thread talks with you and never edits files or makes you wait on research or tools. Every piece of work goes to a background subagent on the smallest model and effort it finds available that can do the job. A subagent's questions come to you through the main thread, and your answer goes back to the same subagent.

## 0.4.2 - 2026-11-17

- update-skills: diffs each skill from the upstream sha in its upstream comment, so the diff still works after a subtree pull was squash-merged.

## 0.4.1 - 2026-11-17

- unslop: each rule is now a one-line instruction with no category headings or worked examples, the word lists in rules 7 and 26 are shorter, rule 22 bans any praise or agreement opener, and rule 24 allows one hedge at most.

## 0.4.0 - 2026-11-17

- implement: once the tests pass and before `code-review`, runs a Right step (subtract what the new code left dead, run `scripts/gates --changed` if the repo has it, refactor with the tests green), and commits the Work and the Right step separately; the subtraction before the work now covers only what the spec makes dead.
- implement-spec: each implementer subagent runs `implement`'s Right step after `tdd` and commits each phase separately.
- intent: checks the tree is clean, the tests are green and the branch is right before starting; labels the size routes Work, Right and Practice, with the Right step for Medium and Large but not Small; and routes refactors to `codebase-design` with one commit per phase.
- gates: new skill. Recommends quality gates (CRAP, duplication, mutation, leftovers, comment and behaviour checks) only when a repo shows a signal for them, and sets up each one you approve: a `scripts/gates` ratchet against `main` from its template, a pre-commit hook, a CI job and agent hooks for the harness it runs in.
- intent: routes adding, checking or removing quality gates and agent hooks to `gates`.
- intent: keeps each playback field to one or two lines, linking the issue instead of restating it, and finishes in five lines at most.
- brainstorm: each round is the idea map, at most one other diagram or demo, numbered one-line ideas and at most three lines of prose; side questions get three lines at most.
- correct: offers a mistake class about how the agent works, or one that needs checking on every edit, commit or pull request, as a gate through `gates`.
- code-review: suggests a gate through `gates` when a smell or standard it flags was flagged in earlier reviews too.
- implement: removes what the change makes dead or redundant before adding anything, and scripts repeated edits after doing the first one by hand.
- to-tickets: work that repeats one mechanical edit across many places starts with a lever ticket, a script or codemod proven on one hand-done instance.
- diagnosing-bugs: after two fixes resting on the same premise fail, writes the premise down and tests it before trying a third.
- code-review: the smell baseline adds Magic Number, Unwanted Comment, Redundant Test, Missing Error Handling and Stale Docs, plus Not Idempotent and Shared Mutable State when the diff writes state.
- codebase-design: new principles to suggest: make illegal states unrepresentable, and parse outside data once at the seam where it comes in. Design It Twice always includes a design that treats a new requirement as if it had been there from the start.
- grill-with-docs: asks for the data shape before any logic is decided.
- tdd: writes comments only from the keep list (legal headers, public API docs, behaviour forced by something external, issue or RFC links), and leaves out any it's unsure of.
- implement: writes comments only from the same keep list.
- code-review: adds a third axis, Comments: a separate sub-agent that didn't write the code reports every added comment outside the keep list, flags comments explaining our own odd code as refactors, and suggests encoding constraint comments with `correct`.

## 0.3.0 - 2026-11-16

- five-whys: new skill. Finds the root cause of something that went wrong by asking "why?" until it reaches a cause you can fix, answering each why from evidence before asking you, then proposes countermeasures and offers to open them as issues.
- intent: sends problems whose cause isn't known to `five-whys` first, and on to `diagnosing-bugs` for any cause that needs reproducing.
- intent: grilling in the Medium and Large routes is done only when every open decision has your answer and `domain-modeling` has recorded the ones it keeps; outside facts such as best practices go through `research` before the work builds on them.

## 0.2.0 - 2026-11-16

- record-philosophy: new skill. Records your stances on how you work, with your reasons, in `PHILOSOPHY.md` as you state them, so you don't have to repeat them; old views are kept as superseded.
- update-skills: checks each upstream idea against `PHILOSOPHY.md` and flags any that conflict with a stance.
- retro: checks the session against `PHILOSOPHY.md` and records stances you stated that aren't there yet.
- how: new skill, from pstack. Explains how a subsystem works or where something should live.
- why: new skill, from pstack. Answers why the code is built a certain way from its commits and PR discussions.
- intent: interfaces, seams and the data model are yours to decide, and the agent suggests patterns for them unprompted; how the code works behind an agreed interface is the agent's call. Once you agree the playback it works without checking in, parking any design decision nothing settled and bringing them all to you together, and still stopping before anything hard to undo.
- intent: in the Medium route, `code-review` fixes that would change an interface or seam come to you as suggestions.
- codebase-design: new "Who decides" section: you decide interfaces, seams, the data model and public APIs; the agent decides what's behind them and parks any undecided one.
- implement: parks work that needs an interface or seam nothing settled, and brings you the decision.
- implement-spec: parks a ticket that needs an interface or seam the spec didn't settle, keeps building the rest, and brings you all parked decisions together; review fixes that would change an interface are parked too.
- prototype: brings you what the prototype showed with a recommendation, and only folds a decision into the real code once you've made it.
- writing-for-agents: new skill, from Matt Pocock. The style guide for writing skills and agent instruction files, which `retro` already loads.
- blast-radius: new skill, from pstack. Finds what a change could break outside its diff and proves the one fact its safety rests on by running real code.
- correct: new skill, from pstack. Finds the mistakes agents keep repeating in a repo and makes each impossible, preferring architecture, types, lints and tests over docs. Architecture and type fixes are proposed to you, not made, and its rule table lives in `CODING_STANDARDS.md`.
- unslop: new skill, from pstack. Cuts AI tells from prose people read; agents can call it themselves when writing PR bodies, specs, reports and docs.
- intent: routes "what could this break" to `blast-radius`, repeated corrections to `correct`, and questions about how or why the code works to `how` and `why`. The Medium route can end with `blast-radius`.
- brainstorm: new skill for when you have no intent yet, just an area to explore. It fans out with subagents through different lenses to avoid same-y ideas, researches prior art in the background, shows everything as an idea map, diagrams and quick throwaway demos instead of walls of text, and can record the result as an issue or notes file to start `/intent` from.
- intent: sends "let's brainstorm" requests to `brainstorm` instead of sizing them, and treats a notes file you point it at, like a brainstorm's record, as the intent.

- intent: new skill, the entry point to the workflow. Tell it what you want to achieve, at any size; it plays back what it understood and checks with you (grilling you first if the intent is unclear), then drives the work through whichever skills it needs, leaves every design decision to you, and gives you the exact command to paste for any skill it can't run.

## 0.1.0 - 2026-11-16

- First versioned release of the stack: code-review, codebase-design, diagnosing-bugs, domain-modeling, grill-with-docs, grilling, handoff, implement, implement-spec, pr, prototype, research, retro, setup-matt-pocock-skills, tdd, to-spec, to-tickets, update-skills and wayfinder.
- Releases: the stack has one version, recorded here and published as a `v<version>` tag and GitHub release.
