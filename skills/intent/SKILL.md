---
name: intent
description: The entry point to my workflow. Tell it what you want to do; it sizes the work, then starts it, calls the right skill, or tells you which command to run next.
argument-hint: "What do you want to do?"
disable-model-invocation: true
---

# Intent

I've told you what I want to do. Your job is to work out what kind of work it is and how big, then get it moving the right way. Don't make the work bigger than it is: most intents are small, and a small one should just get done.

## 1. Look before you ask

Read the intent, then check the facts yourself before you ask me anything:

- The code it touches: how many modules, whether tests and a seam already exist there.
- Any reference I gave you (issue, ticket, map, spec, branch, PR): fetch it and read it.
- The repo's state: current branch, uncommitted changes, and whether `docs/agents/issue-tracker.md` exists.
- Any skill you're about to route to: read its `SKILL.md` first. The summaries below are for orientation, and the skill wins when they disagree.

Finding facts is your job; deciding is mine. Only ask about what the code can't tell you.

## 2. Size it

Put the intent in one of these sizes. The question that decides it is **how many open decisions are there, and can one session hold the whole job?**

| Size | What it looks like |
| --- | --- |
| **Small** | One session, nothing to decide. The change and how to check it are both clear: a typo, a config value, a bug whose cause is known, a small change in one place. |
| **Medium** | One session, but a few decisions are open: what exactly to build, where the seam goes, what "done" means. |
| **Large** | More than one session, but the way there is clear once the open decisions are settled. It can be cut into tickets now. |
| **Huge** | More than one session, and foggy. You can't yet list the tickets, because they depend on decisions no one has made. |

When it's between two sizes, pick the smaller one and say so. It's cheap to step up later; ceremony on a small job is waste.

If you can't size it from the intent and the code, ask one round of questions in the `grilling` format: numbered, each with your recommended answer, worded so "yes" accepts it. Ask only what changes the route. Usually that's one or two questions, not a full grilling.

## 3. Route it

Skills marked **(you)** you call yourself with the Skill tool. Skills marked **(me)** are commands only I can start, so tell me exactly what to type, with its argument.

### By size

- **Small**: start work now. No spec, no tickets.
  - If it changes what code does, call `tdd` (you) where there's a seam to test at.
  - Anything else (docs, a README, comments, copy, config that no test covers) has no behaviour to test: make the change, then check it the way that kind of change is checked, such as links resolving, the page rendering, or the repo's linters passing.
  - If it turns out to be bigger than it looked, stop and size it again.
- **Medium**: settle the decisions first, then build in this session.
  - Call `grilling` (you). Also call `domain-modeling` (you) when the intent names or changes domain terms.
  - When we've reached a shared understanding, check the size again: if the grilling showed it won't fit in one session, carry on with the **Large** route at `/to-spec`.
  - Otherwise build it: with `tdd` (you) at the seams we agreed if it changes what code does, directly if it doesn't. Then call `code-review` (you). With no issue to review against, give it the outcome we agreed, in a few lines, as the spec.
- **Large**: settle the decisions, then turn them into work that more than one session can pick up.
  1. Call `grilling` and `domain-modeling` (you).
  2. Then tell me to run `/to-spec` (me), then `/to-tickets` (me).
  3. Then `/implement-spec <spec>` (me) to build the lot, or `/implement <ticket>` (me) to build one ticket at a time, with `/clear` between tickets.

  Keep the grilling, `/to-spec` and `/to-tickets` in this one session, so the spec and tickets are written from the conversation itself, not a summary of it.
- **Huge**: don't grill it here. Tell me to run `/wayfinder <the intent, in one line>` (me). It charts the decisions as a map on the issue tracker, and works through them one session at a time. When the map is clear, the work joins the **Large** route at `/to-spec`. Keep wayfinder for work that really is foggy, never for a feature that's already well scoped.

While grilling, if a question can be answered by running something (how it behaves, how it looks, how fast it is), don't ask me: answer it with `prototype` (you), or by running the code, and bring back the result.

### By kind

Some intents are a kind of work, whatever their size. These come first:

| The intent is to... | Route |
| --- | --- |
| Understand something: how the code works, why it does something, where something lives | Answer it from the code. Don't change anything; if the answer shows work to do, size that work and say so. |
| Fix something broken, throwing, failing or slow, and the cause isn't known | `diagnosing-bugs` (you). Once the cause is known, size the fix as above. After a hard one, suggest `/retro` (me) to find what would have caught it. |
| Answer "how should this look?" or "does this logic feel right?" | `prototype` (you). See **Research and prototypes** below. |
| Find facts from docs, APIs or other sources outside this repo | `research` (you). See **Research and prototypes** below. |
| Note something to do later, not now | Open one issue for it. See **Issues** below. |
| Stress-test a plan or idea, with nothing to build yet | `grilling` (you) |
| Improve a module's design, find a seam, make code easier to test | `codebase-design` (you), then size the change it proposes |
| Settle terminology, or write a glossary entry or ADR | `domain-modeling` (you) |
| Review changes | `code-review` (you) |
| Write a PR body | `pr` (you) |
| Carry on with a wayfinder map | `/wayfinder <map>` (me) |
| Build a spec that already has tickets | `/implement-spec <spec>` (me) |
| Build one ticket | `/implement <ticket>` (me) |
| Pass the work to a fresh session | `/handoff <what the next session is for>` (me) |
| Look back on a session to improve the setup | `/retro` (me) |
| Pull upstream changes into my skill stack | `/update-skills` (me) |

If a skill exists that isn't in this file, route by its `description`.

### Research and prototypes

Both answer a question; neither is the work itself. So always know which question they're answering, and take the answer back to where it came from.

- **Research** runs in a background agent and leaves a Markdown file with cited sources, where the repo keeps such notes. Carry on with whatever doesn't depend on it while it reads.
  - If it came up while grilling, the questions that wait on it stay open until it reports. Then use what it found to settle them.
  - If it was the whole intent, tell me what it found and where the file is. If the findings show work to do, size that work and say so; don't start it.
- **Prototype**: before you build, say which question it answers and which kind it is: logic or UI. It's throwaway code kept on a `prototype/<name>` branch, out of main.
  - If it came up while grilling, show me the result and settle the question with me.
  - Record the verdict, the question and the answer, where the work will find it: on the issue if there is one; in the spec when the work is on the **Large** route, since `/to-spec` picks it up from this conversation; otherwise in the commit message of the change it led to.

### Issues

Issues live on the tracker set up in `docs/agents/issue-tracker.md`. To open one, follow its "publish to the issue tracker" section.

- **Small** and **Medium** work don't need one. The commit and the PR are the record. If I gave you an issue, close it the way the tracker doc says when the work lands.
- **Large** work gets its issues from `/to-spec` and `/to-tickets`, and **Huge** work from `/wayfinder`. Don't open them by hand.
- **To note something for later**, whether I ask or you find work outside the current intent, open one issue: the problem in a sentence or two, what done looks like, and your guess at its size. Ask me first when you found it yourself. Then go back to what you were doing; don't start it.

### Before you send me to a command

`/to-spec`, `/to-tickets`, `/wayfinder`, `/implement-spec`, `code-review` and opening an issue all use the issue tracker. If `docs/agents/issue-tracker.md` doesn't exist, send me to `/setup-matt-pocock-skills` (me) first, and say that's why.

`/handoff` is only for moving the work somewhere else: another harness, another directory or a colleague. To start fresh in the same place, suggest `/clear` when nothing in this session matters to the next step, and `/compact` when it does.

## 4. Say the route, then go

Before you act, tell me in two or three lines:

- **Intent:** what you understood, in one sentence.
- **Size:** small, medium, large or huge, and the one fact that decided it.
- **Next:** what you're doing now, or the exact command for me to run.

Then:

- If the next step is yours, start it straight away. Don't wait for me to agree to the route; I'll stop you if it's wrong. The exception is anything hard to undo (deleting data, a migration, pushing to a shared branch, anything outside this repo): ask first.
- If the next step is mine, stop there. Give me the command in its own code block, ready to paste.

If the intent holds several separate pieces of work, route each one and ask me which to start with.
