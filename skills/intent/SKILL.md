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
  - If there's a seam to test at, call `tdd` (you). Otherwise make the change and run the checks the repo has.
  - If it turns out to be bigger than it looked, stop and size it again.
- **Medium**: settle the decisions first, then build in this session.
  - Call `grilling` (you). Also call `domain-modeling` (you) when the intent names or changes domain terms.
  - When we've reached a shared understanding, build it with `tdd` (you) at the seams we agreed, then call `code-review` (you).
- **Large**: settle the decisions, then turn them into work that more than one session can pick up.
  1. Call `grilling` and `domain-modeling` (you).
  2. Then tell me to run `/to-spec` (me), then `/to-tickets` (me).
  3. Then `/implement-spec <spec>` (me) to build the lot, or `/implement <ticket>` (me) to build one ticket at a time.
- **Huge**: don't grill it here. Tell me to run `/wayfinder <the intent, in one line>` (me). It charts the decisions as a map on the issue tracker, and works through them one session at a time.

### By kind

Some intents are a kind of work, whatever their size. These come first:

| The intent is to... | Route |
| --- | --- |
| Fix something broken, throwing, failing or slow, and the cause isn't known | `diagnosing-bugs` (you). Once the cause is known, size the fix as above. |
| Answer "how should this look?" or "does this logic feel right?" | `prototype` (you) |
| Find facts from docs, APIs or other sources outside this repo | `research` (you) |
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

### Before you send me to a command

`/to-spec`, `/to-tickets`, `/wayfinder`, `/implement-spec` and `code-review` read the issue tracker. If `docs/agents/issue-tracker.md` doesn't exist, send me to `/setup-matt-pocock-skills` (me) first, and say that's why.

If this session's context is already full of work, suggest `/handoff` (me) before a long next step, so the next skill starts fresh.

## 4. Say the route, then go

Before you act, tell me in two or three lines:

- **Intent:** what you understood, in one sentence.
- **Size:** small, medium, large or huge, and the one fact that decided it.
- **Next:** what you're doing now, or the exact command for me to run.

Then:

- If the next step is yours, start it straight away. Don't wait for me to agree to the route; I'll stop you if it's wrong.
- If the next step is mine, stop there. Give me the command in its own code block, ready to paste.

If the intent holds several separate pieces of work, route each one and ask me which to start with.
