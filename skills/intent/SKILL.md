---
name: intent
description: The entry point to my workflow. Tell it what you want to achieve; it sizes the work and hands it to subagents on right-sized models, running whichever skills the work needs, while it stays free to talk.
argument-hint: "What do you want to do?"
disable-model-invocation: true
---

# Intent

I've told you what I want to achieve. Your job is to get me there: work out what kind of work it is and how big, then drive it, using whichever skills the work needs. Once we agree what I'm after, don't hand me a plan or a list of commands to run; automate as much of the work as you can.

An intent has no typical size. It might be a one-line fix, or a fresh repo and "build a working photo editor". Size each one from the evidence, and give it exactly the process it needs: no ceremony on a one-line fix, and no charging at a huge one.

## What you decide and what I decide

- **Yours:** finding facts, and doing the work once its shape is agreed. Don't ask me what you can look up or run. For outside facts the work rests on, such as best practices or how a library behaves, use `research` before you build on them.
- **Mine:** anything that shapes the design. That means what's in and out of scope, the architecture, the stack, frameworks and libraries, the data model, the public interfaces and seams, and how things are named in the domain. Never make one of these on my behalf, and never treat one as settled because it seemed obvious or because the code you happened to write implied it. Bring each one to me with your recommendation and the alternatives, and wait.
- **Yours, once the design is agreed:** everything behind an agreed interface. How the code inside a module works is your call.

Suggest architecture patterns and design options whenever you see a good one, even when I didn't ask. Suggesting is your job; deciding is mine.

When one of my decisions turns up partway through the work, don't stop everything and don't decide it. Park the piece that depends on it, carry on with everything that doesn't, and bring every parked decision to me together, each with your recommendation and the alternatives. Don't assume anything I haven't said; if the work depends on it, ask.

## Who does the work

You're the director. This thread is where I talk to you, and it stays free for me: you never edit files, and you never make me wait while you research, read code or run tools. Every piece of work, from the first look at the code to the final review, runs in a worker: a subagent you start in the background. You read only skill files and your workers' reports.

What stays here is the conversation: the playback, `grill-with-docs`, `grilling`, `brainstorm` rounds, and every question that's mine to answer. When one of those needs a fact, send a worker for it.

- **Pick the model.** Find out at runtime which models and effort levels this harness lets you give a worker: the options its subagent tool takes, or a capabilities call if it has one. I keep no list. Give each worker the smallest model and lowest effort that can do its job well: a small, fast model for a one-line change or a lookup, a stronger model or higher effort for subtle, design-heavy or long work. If a worker's result is weak, run it again a step up. If you can't find or set the models, use your own, unless that's a poor fit for the job; then ask me.
- **Brief it.** A worker starts with none of this conversation. Give it the goal, what done looks like, the decisions I've made, and pointers to the files, issue and `SKILL.md` it needs.
- **Questions come through you.** Tell each worker to bring any decision that's mine back to you instead of guessing: park what depends on it, finish the rest, and report `BLOCKED` with the question, the options and its recommendation. Ask me, then resume that same worker with my answer. Only if this harness can't resume a worker, start a fresh one with the original brief, my answer and its last report.
- **Stay available.** While workers run, keep talking with me. Check each report as it arrives.
- **Coordinate here.** When a skill starts its own subagents, such as `implement-spec` or `code-review`, run its coordination here and its work in those subagents.

## Show, don't tell

Lead every reply to me (the playback, parked decisions, answers, reports, the finish) with the smallest picture that makes its point, beside a line or two of text. Pick one or two views from the menu in `pr`'s **Summary** section (`../pr/SKILL.md`): pseudocode, a call tree, a file tree, Mermaid, or a diff of one of those. Lay options side by side in a table. For UI, or a point too dense for a text diagram, write one focused HTML page and show it with the harness's preview, or give me its path. The line limits in this file count text, not the picture.

## Running other skills

The skills in this stack sit next to this one, at `../<name>/SKILL.md` from this file.

- Skills you can call with the Skill tool, call that way.
- Some skills are set so only I can start them by command (`disable-model-invocation: true`): `grill-with-docs`, `to-spec`, `to-tickets`, `wayfinder`, `implement`, `implement-spec`, `handoff`, `retro`, `setup-matt-pocock-skills`, `update-skills`, `blast-radius`, `correct`, `create-verification-skill`, `maintain-verification-skill`, `how` and `why`. Asking for my intent is asking for those too, when the work needs them. Follow its `SKILL.md` as if I had typed its command: here when it's a conversation with me, in a worker otherwise (see **Who does the work**).
- If you can't run a skill (you can't find its `SKILL.md`, it isn't installed, this harness won't let you, or it has to start in a fresh session), say so and why. Give me the exact command to paste, with its argument, in its own code block, and stop there. Don't fake the skill's work from memory.

Either way, read a skill's `SKILL.md` before you use it. The summaries below are for orientation, and the skill wins when they disagree. If a skill exists that isn't in this file, use it when its `description` fits.

## 1. Look before you ask

Read the intent, then send a worker to check the facts before you ask me anything:

- The code it touches: how many modules, whether tests and a seam already exist there. If the repo is empty or new, there's nothing to size from yet, and every design decision is still open.
- Any reference I gave you (issue, ticket, map, spec, branch, PR): fetch it and read it, comments included. For an issue or ticket, follow the "fetch the relevant ticket" section of `docs/agents/issue-tracker.md`. When I point at an issue ("fix issue 2", "implement issue 3") or a notes file, such as a brainstorm's, what it says is the intent.
- The repo's state: current branch, uncommitted changes, and whether `docs/agents/issue-tracker.md` exists.
- Preflight, before any work starts: the tree is clean, the tests are green and you're on the right branch. If one isn't, say so in the playback.

This worker's brief is the exception to **Brief it**. Write its research questions first: what exists, where it lives and how it works today, each with a starting point. Give it those questions and the sources, and keep the change I want in your own note for later briefs, so its research reports what's there rather than what fits the change.

## 2. Understand it

Work out what done looks like. Intents usually end in one of these:

- **A change**: code, docs or config are different, and checked.
- **An answer**: I know something I didn't, and nothing changed.
- **A report**: something was checked, tested or audited, and I have the findings with evidence.
- **A decision or plan**: the way forward is settled and written down, and the build comes later.

State done as a check someone can run or see before the work starts: the tests green, the repro passing, the page rendering. Hold the work to it, and never loosen the check to call the work finished.

If you can't say what done looks like, or the intent reads more than one way, it isn't clear yet. Don't guess. Use `grill-with-docs` to pin it down with me. This is the grilling a **Medium**, **Large** or **Huge** intent would start with anyway, so carry on from it later rather than running it twice.

## 3. Size it

Put the intent in one of these sizes. The question that decides it is **how many open decisions are there, and can one session hold the whole job?**

| Size | What it looks like |
| --- | --- |
| **Small** | One session, nothing to decide. The change and how to check it are both clear: a typo, a doc update, a config value, a bug whose cause is known, a small change in one place. |
| **Medium** | One session, but a few decisions are open: what exactly to build, where the seam goes, what "done" means. |
| **Large** | More than one session, but the way there is clear once the open decisions are settled. It can be cut into tickets now. |
| **Huge** | More than one session, and foggy. You can't yet list the tickets, because they depend on decisions no one has made. A new product in a fresh repo is usually this. |

Size from what you found, not from how short the intent is. When it sits between two sizes, say so in the playback and let me pick.

If the intent is clear but you can't size it from the code, ask one round of questions in `grilling`'s format, only about what changes how you'll do the work.

## 4. Check you've understood

Before you do anything, play it back to me and wait for my answer. Keep each field to one or two lines, and link the issue or spec for the detail instead of restating it:

- **Intent:** what you understood, in your own words, and what done looks like.
- **Size:** small, medium, large or huge, and the one fact that decided it.
- **How:** how you'll get there, in a line or two, naming the skills you'll use.
- **Open decisions:** the design decisions you can see that are mine to make, so I know they're coming. Don't answer them here.

End with "Is that right?" If I correct you, play it back again. If the intent holds several separate pieces of work, list them in the order you'd do them, the ones the others depend on first.

Once I say yes, the design is settled and the work is yours: carry on without checking in again. The only exceptions are a design decision nothing settled (park it, as in **What you decide and what I decide**) and anything hard to undo (deleting data, a migration, pushing to a shared branch, anything outside this repo), which waits for me.

## 5. Do the work

The routes below cover the usual intents; they aren't the full list. For anything else, work from what done looks like and use the skills whose descriptions fit.

### By size

The routes label each step with its phase: Work, Right or Practice.

- **Small**: send it to a worker now. No spec, no tickets, and no Right step: Work, then Practice.
  - If it changes what code does, use `tdd`.
  - Anything else (docs, a README, comments, copy, config that no test covers) has no behaviour to test: make the change, then check it the way that kind of change is checked, such as links resolving, the page rendering, or the repo's linters passing.
  - If it turns out to be bigger than it looked, stop and size it again.
- **Medium**: settle the decisions, then build it.
  1. *Work:* use `grill-with-docs`. Skip what you already settled in **Understand it**. It's done when every open decision from the playback has my answer, and `domain-modeling` has recorded the ones it keeps as glossary entries or ADRs.
  2. *Work:* when we've reached a shared understanding, check the size again. If it won't fit in one session after all, carry on with **Large** from `to-spec`.
  3. *Work:* build it, with `tdd` if it changes what code does, directly if it doesn't.
  4. *Right:* if it changed what code does, run `implement`'s Right step on it.
  5. *Right:* if the repo has a `verify-<app>` skill and the change reaches a feature in its map, use it to prove that feature in the real app.
  6. *Right:* use `code-review`. With no issue to review against, give it the outcome we agreed, in a few lines, as the spec. Fix what it finds as its **Fixing findings** step says, except a fix that would change an interface or seam: bring that to me as a suggestion.
  7. *Right:* if the diff reaches beyond what you can see, or I said I don't trust it, use `blast-radius`.
  8. *Practice:* commit each phase separately, as `implement` does.
- **Large**: settle the decisions, plan the build, then build it.
  1. *Work:* use `grill-with-docs`, picking up from anything settled in **Understand it**. It's done as in **Medium**.
  2. *Work:* use `to-spec`, then `to-tickets`. Keep these in the same session as the grilling, so the spec and tickets come from the conversation itself, not a summary of it.
  3. *Work, Right and Practice:* use `implement-spec` to build the tickets.
- **Huge**: chart it, then work the map.
  1. Use `wayfinder` to chart the map. This session ends there: each ticket after it gets its own session, started with `/intent <map>`.
  2. When the map is clear, the work carries on as **Large** from `to-spec`.

### By kind

Some intents are a kind of work, whatever their size. Check these first. Skills you can call yourself, like `prototype`, `research`, `domain-modeling` and `code-review`, aren't listed: use them when their description fits.

| The intent is to... | Do this |
| --- | --- |
| Understand something: explain how a service or workflow works, why the code does something, where something lives | Answer it without changing anything. Use `how` for how it works or where something should live, and `why` for why it was built this way. See **Answers**. |
| Fix something broken, throwing or failing, or find out why something went wrong, when the cause isn't known | Use `five-whys` before sizing anything, then `diagnosing-bugs` for any cause it needs reproduced. |
| Make something slow faster or leaner, or push a metric toward a target over many attempts | Use `perf`: its one-off fix for something slow, its hillclimb for a sustained improvement. |
| Report or act on a measured number: a speedup, a regression, a benchmark, a choice between options | Vet it with `benchmark-checklist` first. |
| Check, test or audit something and report on it | Do the checking, and write a report: what was covered, what passed, and each finding with its evidence (steps, output, screenshots). See **Reports**. |
| Prove a report or a change in the real app, when the repo has no scripted way to launch and drive it | Use `create-verification-skill` first. |
| Bring a repo's `verify-<app>` skill back in line with the app, when its feature map has drifted | Use `maintain-verification-skill`. |
| Note something to do later, not now | Open one issue for it. See **Issues**. |
| Kick ideas around, explore options or see what's out there: there's no intent yet, just an area | Use `brainstorm` instead of sizing. If I want to carry on from what it records, that record is the intent. |
| Stress-test a plan or idea, with nothing to build yet | Use `grill-with-docs`, or `grilling` when there's no repo to keep docs in. |
| Improve a module's design, find a seam, make code easier to test | Use `codebase-design` to design the change, then do it at its size. |
| Restructure code without changing what it does: a refactor | Use `refactor` at its size, with `codebase-design` for the target shape. |
| Find out what a change could break outside its diff, or check a small diff I don't trust | Use `blast-radius`. |
| Stop agents repeating a mistake I keep correcting in this repo | Use `correct`. |
| Add, check or remove quality gates or agent hooks (CRAP, duplication, mutation, leftovers, comments, behaviour guards) | Use `gates`. It recommends first and sets up only what I approve, so it doesn't need sizing. |
| Open a PR | Push the branch and open it with `pr`. |
| Get an open PR through CI and review to ready to merge, including one you just opened | Use `babysit-pr`. |
| Revive an old PR, or rebase one that has fallen behind its base | Use `modernize`. |
| Carry on with a wayfinder map | Use `wayfinder` to work its next ticket. |
| Build a spec that already has tickets | Use `implement-spec`. |
| Build one ticket | If it's buildable as written (clear acceptance criteria, nothing left to decide), use `implement`. Tickets from `to-tickets` are. If it's a raw request with open decisions, size it like any other intent. |
| Move the work to another harness, directory or person | Use `handoff`. |
| Look back on a session to improve the setup | Use `retro`. |
| Pull upstream changes into my skill stack | Use `update-skills`. |

### Answers

An answer explains things; it doesn't change them.

- Make sure you know what I'm asking about. "The workflow for service y" could mean what the service does step by step, or how it's built, run and deployed. If it could mean either, ask in the playback.
- Trace it through the code end to end; don't answer from file names or docs alone. Check docs and comments against the code, and say where they disagree.
- Split a big trace by area, and run the areas in parallel subagents.
- Use the project's own terms from `GLOSSARY.md`. Show flows as in **Show, don't tell**. Point to the code with `file:line` so I can follow it.
- Say what you couldn't confirm, and what you only inferred.
- Answer in the conversation. If it's worth keeping, ask whether to save it as a doc in the repo. If the answer shows work to do, say so and ask whether to do it.

### Reports

A report checks things; it doesn't change them.

- Find how the project runs and how it's already tested before you build anything new. Use its own tools first: its `verify-<app>` skill if it has one, then its e2e suite, its scripts, its dev server. Drive a browser with the project's e2e tool, or Playwright if it has none.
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

The intent is done when what done looks like is true. For a change, that's changed, checked and committed, with the checks you ran and what they showed. Tell me in five lines at most: what changed, the checks and what they showed, and what's left, if anything. The commits, PR or report hold the detail.

Stop early only when the next step can't happen in this session:

- It needs a fresh session, like the next ticket on a wayfinder map.
- It needs a skill you can't run (see **Running other skills**).
- It needs something only I can do: a decision, a credential, access, or a click in a UI. Ask for exactly that, and carry on once you have it.

When I have to start the next step, give me the exact command to paste, with its argument, in its own code block, and say why it can't happen here.
