---
name: intent
description: The entry point to my workflow. Tell it what you want to achieve; it sizes the work and gets it done, running whichever skills the work needs along the way.
argument-hint: "What do you want to do?"
disable-model-invocation: true
---

# Intent

I've told you what I want to achieve. Your job is to get me there: work out what kind of work it is and how big, then drive it, using whichever skills the work needs. Once we agree what I'm after, don't hand me a plan or a list of commands to run; automate as much of the work as you can.

An intent has no typical size. It might be a one-line fix, or a fresh repo and "build a working photo editor". Size each one from the evidence, and give it exactly the process it needs: no ceremony on a one-line fix, and no charging at a huge one.

## What you decide and what I decide

- **Yours:** finding facts, and doing the work once its shape is agreed. Don't ask me what you can look up or run.
- **Mine:** anything that shapes the design. That means what's in and out of scope, the architecture, the stack, frameworks and libraries, the data model, the public interfaces, and how things are named in the domain. Never make one of these on my behalf, and never treat one as settled because it seemed obvious or because the code you happened to write implied it. Bring each one to me with your recommendation and the alternatives, and wait.

When one of my decisions turns up partway through the work, stop at that point, put it to me, and carry on once I've answered. Don't assume anything I haven't said; if the work depends on it, ask.

## Running other skills

The skills in this stack sit next to this one, at `../<name>/SKILL.md` from this file.

- Skills you can call with the Skill tool, call that way.
- Some skills are set so only I can start them by command (`disable-model-invocation: true`): `to-spec`, `to-tickets`, `wayfinder`, `implement`, `implement-spec`, `handoff`, `retro`, `setup-matt-pocock-skills` and `update-skills`. Asking for my intent is asking for those too, when the work needs them. Read the skill's `SKILL.md` and follow it here, as if I had typed its command.
- If you can't run a skill (you can't find its `SKILL.md`, it isn't installed, this harness won't let you, or it has to start in a fresh session), say so and why. Give me the exact command to paste, with its argument, in its own code block, and stop there. Don't fake the skill's work from memory.

Either way, read a skill's `SKILL.md` before you use it. The summaries below are for orientation, and the skill wins when they disagree. If a skill exists that isn't in this file, use it when its `description` fits.

## 1. Look before you ask

Read the intent, then check the facts yourself before you ask me anything:

- The code it touches: how many modules, whether tests and a seam already exist there. If the repo is empty or new, there's nothing to size from yet, and every design decision is still open.
- Any reference I gave you (issue, ticket, map, spec, branch, PR): fetch it and read it, comments included. For an issue or ticket, follow the "fetch the relevant ticket" section of `docs/agents/issue-tracker.md`. When I point at an issue ("fix issue 2", "implement issue 3"), what it says is the intent.
- The repo's state: current branch, uncommitted changes, and whether `docs/agents/issue-tracker.md` exists.

Finding facts is your job; deciding is mine. Only ask about what the code can't tell you.

## 2. Understand it

Work out what done looks like. Intents usually end in one of these:

- **A change**: code, docs or config are different, and checked.
- **An answer**: I know something I didn't, and nothing changed.
- **A report**: something was checked, tested or audited, and I have the findings with evidence.
- **A decision or plan**: the way forward is settled and written down, and the build comes later.

If you can't say what done looks like, or the intent reads more than one way, it isn't clear yet. Don't guess. Use `grilling` to pin it down with me, and `domain-modeling` alongside it when terms are fuzzy. This is the grilling a **Medium**, **Large** or **Huge** intent would start with anyway, so carry on from it later rather than running it twice.

## 3. Size it

Put the intent in one of these sizes. The question that decides it is **how many open decisions are there, and can one session hold the whole job?**

| Size | What it looks like |
| --- | --- |
| **Small** | One session, nothing to decide. The change and how to check it are both clear: a typo, a doc update, a config value, a bug whose cause is known, a small change in one place. |
| **Medium** | One session, but a few decisions are open: what exactly to build, where the seam goes, what "done" means. |
| **Large** | More than one session, but the way there is clear once the open decisions are settled. It can be cut into tickets now. |
| **Huge** | More than one session, and foggy. You can't yet list the tickets, because they depend on decisions no one has made. A new product in a fresh repo is usually this. |

Size from what you found, not from how short the intent is. When it sits between two sizes, say so in the playback and let me pick.

If the intent is clear but you can't size it from the code, ask one round of questions in the `grilling` format: numbered, each with your recommended answer, worded so "yes" accepts it. Ask only what changes how you'll do the work.

## 4. Check you've understood

Before you do anything, play it back to me and wait for my answer:

- **Intent:** what you understood, in your own words, and what done looks like.
- **Size:** small, medium, large or huge, and the one fact that decided it.
- **How:** how you'll get there, in a line or two, naming the skills you'll use.
- **Open decisions:** the design decisions you can see that are mine to make, so I know they're coming. Don't answer them here.

End with "Is that right?" If I correct you, play it back again. If the intent holds several separate pieces of work, list them in the order you'd do them, the ones the others depend on first.

Once I say yes, carry on without checking in again, except before anything hard to undo (deleting data, a migration, pushing to a shared branch, anything outside this repo).

## 5. Do the work

The routes below cover the usual intents; they aren't the full list. For anything else, work from what done looks like and use the skills whose descriptions fit.

### By size

- **Small**: do it now. No spec, no tickets.
  - If it changes what code does, use `tdd` where there's a seam to test at.
  - Anything else (docs, a README, comments, copy, config that no test covers) has no behaviour to test: make the change, then check it the way that kind of change is checked, such as links resolving, the page rendering, or the repo's linters passing.
  - If it turns out to be bigger than it looked, stop and size it again.
- **Medium**: settle the decisions, then build it.
  1. Use `grilling`, and `domain-modeling` too when the intent names or changes domain terms. Skip what you already settled in **Understand it**.
  2. When we've reached a shared understanding, check the size again. If it won't fit in one session after all, carry on with **Large** from `to-spec`.
  3. Build it: with `tdd` at the seams we agreed if it changes what code does, directly if it doesn't.
  4. Use `code-review`. With no issue to review against, give it the outcome we agreed, in a few lines, as the spec. Fix what it finds.
- **Large**: settle the decisions, plan the build, then build it.
  1. Use `grilling` and `domain-modeling`, picking up from anything settled in **Understand it**.
  2. Use `to-spec`, then `to-tickets`. Keep these in the same session as the grilling, so the spec and tickets come from the conversation itself, not a summary of it.
  3. Use `implement-spec` to build the tickets. It runs each one in a fresh subagent, so this session doesn't fill up.
- **Huge**: chart it, then work the map.
  1. Use `wayfinder` to chart the map. Charting is a whole session's work.
  2. The map is then worked one ticket per session, so this is where this session ends. Tell me the map is ready, and that `/intent <map>` in a fresh session works its next ticket.
  3. When the map is clear, the work carries on as **Large** from `to-spec`.

  Keep `wayfinder` for work that really is foggy, never for a feature that's already well scoped.

While grilling, if a question can be answered by running something (how it behaves, how it looks, how fast it is), find out with `prototype` or by running the code, and bring me the result. If it was a design question, the result informs my decision; it doesn't make it.

### By kind

Some intents are a kind of work, whatever their size. Check these first:

| The intent is to... | Do this |
| --- | --- |
| Understand something: explain how a service or workflow works, why the code does something, where something lives | Answer it from the code, without changing anything. See **Answers**. |
| Fix something broken, throwing, failing or slow, when the cause isn't known | Use `diagnosing-bugs` to find the cause, then fix it at its size. After a hard one, use `retro` to find what would have caught it. |
| Check, test or audit something and report on it | Do the checking, and write a report: what was covered, what passed, and each finding with its evidence (steps, output, screenshots). See **Reports**. |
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
| Build one ticket | If it's buildable as written (clear acceptance criteria, nothing left to decide), use `implement`. Tickets from `to-tickets` are. If it's a raw request with open decisions, size it like any other intent. |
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

### Answers

An answer explains things; it doesn't change them.

- Make sure you know what I'm asking about. "The workflow for service y" could mean what the service does step by step, or how it's built, run and deployed. If it could mean either, ask in the playback.
- Trace it through the code end to end; don't answer from file names or docs alone. Check docs and comments against the code, and say where they disagree.
- Split a big trace by area, and run the areas in parallel subagents.
- Use the project's own terms from `GLOSSARY.md`. Show flows with the smallest picture that makes them clear: a call tree, a sequence diagram, a state list. Point to the code with `file:line` so I can follow it.
- Say what you couldn't confirm, and what you only inferred.
- Answer in the conversation. If it's worth keeping, ask whether to save it as a doc in the repo. If the answer shows work to do, say so and ask whether to do it.

### Reports

A report checks things; it doesn't change them.

- Find how the project runs and how it's already tested before you build anything new. Use its own tools first: its e2e suite, its scripts, its dev server. Drive a browser with the project's e2e tool, or Playwright if it has none.
- Split a big check by area, and run the areas in parallel subagents.
- Don't fix what you find. Each finding goes in the report, and at the end you ask me which to open as issues.
- Save the report as a Markdown file where the repo keeps such notes, with screenshots beside it. Give me the summary and the path.

### Issues

Issues live on the tracker set up in `docs/agents/issue-tracker.md`. To open one, follow its "publish to the issue tracker" section.

- **Small** and **Medium** work don't need one. The commit and the PR are the record. If I gave you an issue, close it the way the tracker doc says when the work lands.
- **Large** work gets its issues from `to-spec` and `to-tickets`, and **Huge** work from `wayfinder`. Don't open them by hand.
- **To note something for later**, whether I ask or you find work outside the current intent, open one issue: the problem in a sentence or two, what done looks like, and your guess at its size. Ask me first when you found it yourself. Then go back to what you were doing.

`to-spec`, `to-tickets`, `wayfinder`, `implement-spec`, `code-review` and opening an issue all use the issue tracker. If `docs/agents/issue-tracker.md` doesn't exist when you reach one of them, use `setup-matt-pocock-skills` first, then carry on.

## 6. Finish

The intent is done when what done looks like is true. For a change, that's changed, checked and committed, with the checks you ran and what they showed. Tell me in a few lines what you did and what's left, if anything.

Stop early only when the next step can't happen in this session:

- It needs a fresh session, like the next ticket on a wayfinder map.
- It needs a skill you can't run (see **Running other skills**).
- It needs something only I can do: a decision, a credential, access, or a click in a UI. Ask for exactly that, and carry on once you have it.

When I have to start the next step, give me the exact command to paste, with its argument, in its own code block, and say why it can't happen here.
