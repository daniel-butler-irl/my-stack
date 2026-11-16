---
name: intent
description: The entry point to my workflow. Tell it what you want to achieve; it sizes the work and gets it done, running whichever skills the work needs along the way.
argument-hint: "What do you want to do?"
disable-model-invocation: true
---

# Intent

I've told you what I want to achieve. Your job is to achieve it: work out what kind of work it is and how big, then do it, using whichever skills the work needs. Don't hand me a plan or a list of commands to run; carry the work as far as it can go in this session.

Don't make the work bigger than it is, either. Most intents are small, and a small one should just get done.

## Running other skills

The skills in this stack sit next to this one, at `../<name>/SKILL.md` from this file.

- Skills you can call with the Skill tool, call that way.
- Some skills are set so only I can start them by command (`disable-model-invocation: true`): `to-spec`, `to-tickets`, `wayfinder`, `implement`, `implement-spec`, `handoff`, `retro`, `setup-matt-pocock-skills` and `update-skills`. Asking for my intent is asking for those too, when the work needs them. Read the skill's `SKILL.md` and follow it here, as if I had typed its command.

Either way, read a skill's `SKILL.md` before you use it. The summaries below are for orientation, and the skill wins when they disagree. If a skill exists that isn't in this file, use it when its `description` fits.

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
| **Small** | One session, nothing to decide. The change and how to check it are both clear: a typo, a doc update, a config value, a bug whose cause is known, a small change in one place. |
| **Medium** | One session, but a few decisions are open: what exactly to build, where the seam goes, what "done" means. |
| **Large** | More than one session, but the way there is clear once the open decisions are settled. It can be cut into tickets now. |
| **Huge** | More than one session, and foggy. You can't yet list the tickets, because they depend on decisions no one has made. |

When it's between two sizes, pick the smaller one. It's cheap to step up later; ceremony on a small job is waste.

If you can't size it from the intent and the code, ask one round of questions in the `grilling` format: numbered, each with your recommended answer, worded so "yes" accepts it. Ask only what changes how you'll do the work: usually one or two questions, not a full grilling.

## 3. Say what you're doing, then do it

Tell me in two or three lines, then start straight away:

- **Intent:** what you understood, in one sentence.
- **Size:** small, medium, large or huge, and the one fact that decided it.
- **Doing:** what you're starting now.

Don't wait for me to agree; I'll stop you if it's wrong. The exception is anything hard to undo (deleting data, a migration, pushing to a shared branch, anything outside this repo): ask first.

If the intent holds several separate pieces of work, say so, then do them one at a time, the ones the others depend on first.

## 4. Do the work

### By size

- **Small**: do it now. No spec, no tickets.
  - If it changes what code does, use `tdd` where there's a seam to test at.
  - Anything else (docs, a README, comments, copy, config that no test covers) has no behaviour to test: make the change, then check it the way that kind of change is checked, such as links resolving, the page rendering, or the repo's linters passing.
  - If it turns out to be bigger than it looked, stop and size it again.
- **Medium**: settle the decisions, then build it.
  1. Use `grilling`, and `domain-modeling` too when the intent names or changes domain terms.
  2. When we've reached a shared understanding, check the size again. If it won't fit in one session after all, carry on with **Large** from `to-spec`.
  3. Build it: with `tdd` at the seams we agreed if it changes what code does, directly if it doesn't.
  4. Use `code-review`. With no issue to review against, give it the outcome we agreed, in a few lines, as the spec. Fix what it finds.
- **Large**: settle the decisions, plan the build, then build it.
  1. Use `grilling` and `domain-modeling`.
  2. Use `to-spec`, then `to-tickets`. Keep these in the same session as the grilling, so the spec and tickets come from the conversation itself, not a summary of it.
  3. Use `implement-spec` to build the tickets. It runs each one in a fresh subagent, so this session doesn't fill up.
- **Huge**: chart it, then work the map.
  1. Use `wayfinder` to chart the map. Charting is a whole session's work.
  2. The map is then worked one ticket per session, so this is where this session ends. Tell me the map is ready, and that `/intent <map>` in a fresh session works its next ticket.
  3. When the map is clear, the work carries on as **Large** from `to-spec`.

  Keep `wayfinder` for work that really is foggy, never for a feature that's already well scoped.

While grilling, if a question can be answered by running something (how it behaves, how it looks, how fast it is), don't ask me: answer it with `prototype`, or by running the code, and bring back the result.

### By kind

Some intents are a kind of work, whatever their size. Check these first:

| The intent is to... | Do this |
| --- | --- |
| Understand something: how the code works, why it does something, where something lives | Answer it from the code, without changing anything. If the answer shows work to do, say so and ask whether to do it. |
| Fix something broken, throwing, failing or slow, when the cause isn't known | Use `diagnosing-bugs` to find the cause, then fix it at its size. After a hard one, use `retro` to find what would have caught it. |
| Answer "how should this look?" or "does this logic feel right?" | Use `prototype`. See **Research and prototypes**. |
| Find facts from docs, APIs or other sources outside this repo | Use `research`. See **Research and prototypes**. |
| Note something to do later, not now | Open one issue for it. See **Issues**. |
| Stress-test a plan or idea, with nothing to build yet | Use `grilling`. |
| Improve a module's design, find a seam, make code easier to test | Use `codebase-design` to design the change, then do it at its size. |
| Settle terminology, or write a glossary entry or ADR | Use `domain-modeling`. |
| Review changes | Use `code-review`. |
| Open a PR | Push the branch and open it, with the body written by `pr`. |
| Carry on with a wayfinder map | Use `wayfinder` to work its next ticket. One ticket per session. |
| Build a spec that already has tickets | Use `implement-spec`. |
| Build one ticket | Use `implement`. |
| Move the work to another harness, directory or person | Use `handoff`. |
| Look back on a session to improve the setup | Use `retro`. |
| Pull upstream changes into my skill stack | Use `update-skills`. |

### Research and prototypes

Both answer a question; neither is the work itself. Know which question they're answering, and take the answer back to the work that raised it.

- **Research** runs in a background agent and leaves a Markdown file with cited sources, where the repo keeps such notes. Carry on with whatever doesn't depend on it while it reads.
  - If it came up while grilling, the questions that wait on it stay open until it reports. Then use what it found to settle them.
  - If it was the whole intent, give me the answer and where the file is.
- **Prototype**: before you build it, say which question it answers and which kind it is: logic or UI. It's throwaway code kept on a `prototype/<name>` branch, out of main.
  - If it came up while grilling, show me the result and settle the question with me, then carry on.
  - Record the verdict, the question and the answer, where the work will find it: on the issue if there is one; in the spec when the work is **Large**; otherwise in the commit message of the change it led to.

### Issues

Issues live on the tracker set up in `docs/agents/issue-tracker.md`. To open one, follow its "publish to the issue tracker" section.

- **Small** and **Medium** work don't need one. The commit and the PR are the record. If I gave you an issue, close it the way the tracker doc says when the work lands.
- **Large** work gets its issues from `to-spec` and `to-tickets`, and **Huge** work from `wayfinder`. Don't open them by hand.
- **To note something for later**, whether I ask or you find work outside the current intent, open one issue: the problem in a sentence or two, what done looks like, and your guess at its size. Ask me first when you found it yourself. Then go back to what you were doing.

`to-spec`, `to-tickets`, `wayfinder`, `implement-spec`, `code-review` and opening an issue all use the issue tracker. If `docs/agents/issue-tracker.md` doesn't exist when you reach one of them, use `setup-matt-pocock-skills` first, then carry on.

## 5. Finish

The intent is done when the work is: changed, checked, and committed, with the checks you ran and what they showed. Tell me in a few lines what you did and what's left, if anything.

Stop early only when the next step can't happen in this session:

- It needs a fresh session, like the next ticket on a wayfinder map. Tell me the `/intent` to start it with.
- It needs something only I can do: a decision, a credential, access, or a click in a UI. Ask for exactly that, and carry on once you have it.
