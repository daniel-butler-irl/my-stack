# my-stack

My personal stack of agent skills. It writes down how I actually work so an agent can follow the same workflow.

I don't follow any one skill framework. I pick and choose skills from other people's frameworks when I need them or when they fit how I work, then tweak them for my own use. Some skills here are my own; others started life somewhere else and have been reshaped to suit me.

## What this repository is (and isn't)

This is **not** a skill pack you're meant to install and use as-is. The skills here reflect my habits, my tools and my preferences, and many of them won't fit how you work.

Use it as a **template**: a worked example of how one developer turned their workflow into skills. Read it, take what's useful, and rewrite the rest so it matches yours.

## How to use it

1. **Read through the skills.** Look at what each one covers and how it's written: what it tells the agent to do, when it should trigger, and what it leaves out.
2. **Fork or copy the repository** into your own account.
3. **Customize.** Edit each skill to fit your workflow, delete the ones that don't apply, and add your own.
4. **Make it yours.** Rename the repository if you want, and update this README to describe *your* stack.

The value isn't in the specific skills. It's in the approach: being explicit about how you work, so an agent can work the same way.

## Install

Install with [`npx skills`](https://github.com/vercel-labs/skills). It asks which skills and which agents (Claude Code, Codex, Cursor and others) to install to:

```bash
npx skills add daniel-butler-irl/my-stack              # into this project
npx skills add daniel-butler-irl/my-stack -g           # for your user, in every project
npx skills add daniel-butler-irl/my-stack@v0.5.0       # a specific release
npx skills add daniel-butler-irl/my-stack -s intent    # one skill
npx skills add daniel-butler-irl/my-stack --all        # every skill, every agent, no prompts
npx skills add daniel-butler-irl/my-stack -l           # list the skills without installing
```

Update later with `npx skills update`. In a project with a `skills-lock.json`, `npx skills install` restores the skills it records.

Install the whole stack rather than single skills: `intent` hands work to the other skills, so it needs them installed beside it. Once they're installed, start with `/intent <what you want>`.

## The skills

Start with [`/intent`](skills/intent/SKILL.md). Tell it what you want; it sizes the work and runs the other skills as the work needs them. Agents suggest designs and I make the decisions; once those are made, the agent works on its own. [`PHILOSOPHY.md`](PHILOSOPHY.md) has the reasons.

"Mine" means I wrote it. The rest started from a skill in `vendor/` and I've reshaped it; the upstream comment in each `SKILL.md` says where it came from.

| Stage | Skill | What it's for | Origin |
| --- | --- | --- | --- |
| Start | `intent` | The entry point: sizes the work and drives it through the other skills | Mine |
| Start | `brainstorm` | Exploring an area before there's an intent | Mine |
| Settle decisions | `grilling` | A relentless interview to stress-test a plan or idea | Matt Pocock |
| Settle decisions | `grill-with-docs` | Grilling that writes the glossary and ADRs as it goes | Matt Pocock |
| Settle decisions | `domain-modeling` | Keeping the project's glossary and ADRs | Matt Pocock |
| Settle decisions | `codebase-design` | Deep modules, interfaces and seams, and who decides them | Matt Pocock |
| Settle decisions | `prototype` | Throwaway code to answer a design question | Matt Pocock |
| Settle decisions | `vibe-prototype` | Vibe codes a whole prototype by feel, on a branch that's never merged | Mine |
| Settle decisions | `research` | Facts from primary sources, saved as notes | Matt Pocock |
| Plan | `to-spec` | Turns the conversation into a spec on the issue tracker | Matt Pocock |
| Plan | `prototype-to-spec` | Turns a vibe prototype's ideas into a spec on the issue tracker | Mine |
| Plan | `to-tickets` | Breaks a spec into tickets with blocking edges | Matt Pocock |
| Plan | `wayfinder` | Maps work too big for one session as decision tickets | Matt Pocock |
| Build | `tdd` | Red, green, refactor at agreed seams | Matt Pocock |
| Build | `implement` | Builds one ticket | Matt Pocock |
| Build | `implement-spec` | Builds a whole spec's tickets with parallel subagents | Matt Pocock |
| Build | `diagnosing-bugs` | The diagnosis loop for hard bugs and slowdowns | Matt Pocock |
| Check | `code-review` | Reviews a diff against the standards and the spec | Matt Pocock |
| Check | `blast-radius` | Finds what a change breaks outside its diff, and proves it's safe | pstack |
| Understand | `how` | Explains how a subsystem works or where something belongs | pstack |
| Understand | `why` | Explains why code is built a certain way, from its history | pstack |
| Ship | `pr` | Writes the PR body | Matt Pocock |
| Write | `unslop` | Cuts AI tells from prose people read | pstack |
| Write | `writing-for-agents` | How to write skills and agent instruction files | Matt Pocock |
| Improve | `retro` | Looks back on a session to improve the setup | Matt Pocock |
| Improve | `correct` | Makes mistakes agents keep repeating impossible | pstack |
| Improve | `record-philosophy` | Records my stances and reasons in `PHILOSOPHY.md` | Mine |
| Hand off | `handoff` | Compacts the session for another agent | Matt Pocock |
| Set up | `setup-matt-pocock-skills` | Sets up a repo's issue tracker and docs for these skills | Matt Pocock |
| Set up | `update-skills` | Pulls upstream changes and proposes them to my skills | Mine |

## Layout

Each skill lives in its own directory under `skills/`, with a `SKILL.md` file that holds the skill's name, its description (which controls when it triggers) and its instructions:

```
skills/
  <skill-name>/
    SKILL.md
    agents/
      openai.yaml  # optional: Codex display name and invocation policy
PHILOSOPHY.md      # what I think about how I work, and why
CHANGELOG.md       # the stack's version and release notes
scripts/
  release.py       # checks the changelog and publishes releases
vendor/
  SOURCES.md
  <source>/        # someone else's skill repository, for reference only
```

The skills are plain Markdown. There is nothing to build: copy the skills to wherever your agent loads them from, or install them as in [Install](#install).

## Releases

The stack has one version for all the skills. [`CHANGELOG.md`](CHANGELOG.md) holds it, with the notes for each release, and changes collect under `## Unreleased` until I cut a release by giving them a version number. When that lands on `main`, the `Release` workflow tags it `v<version>` and publishes a GitHub release. To install a release, see [Install](#install).

## Reference skills

`vendor/` holds other people's skill repositories as git subtrees, listed in [`vendor/SOURCES.md`](vendor/SOURCES.md). They're reference material, never loaded as skills. I copy a skill I like into `skills/` and make it my own, and an agent keeps the references up to date and tells me when upstream has ideas worth bringing in.

The rules are in [`AGENTS.md`](AGENTS.md), so any agent follows them. The update itself is the [`update-skills`](skills/update-skills/SKILL.md) skill: `/update-skills` pulls every source and proposes upstream changes to my skills, with the reasons I might want each one. Licenses that come with a vendored source stay with that source.
