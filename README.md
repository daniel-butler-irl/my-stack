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

## Layout

Each skill lives in its own directory under `skills/`, with a `SKILL.md` file that holds the skill's name, its description (which controls when it triggers) and its instructions:

```
skills/
  <skill-name>/
    SKILL.md
    agents/
      openai.yaml  # optional: Codex display name and invocation policy
CHANGELOG.md       # the stack's version and release notes
scripts/
  release.py       # checks the changelog and publishes releases
vendor/
  SOURCES.md
  <source>/        # someone else's skill repository, for reference only
```

The skills are plain Markdown. There is nothing to build: copy the skills to wherever your agent loads them from, or install them with [`npx skills`](https://github.com/vercel-labs/skills).

## Releases

The stack has one version for all the skills. [`CHANGELOG.md`](CHANGELOG.md) holds it, with the notes for each release, and changes collect under `## Unreleased` until I cut a release by giving them a version number. When that lands on `main`, the `Release` workflow tags it `v<version>` and publishes a GitHub release.

```bash
npx skills add daniel-butler-irl/my-stack           # latest on main
npx skills add daniel-butler-irl/my-stack@v1.0.0    # a specific release
```

## Reference skills

`vendor/` holds other people's skill repositories as git subtrees, listed in [`vendor/SOURCES.md`](vendor/SOURCES.md). They're reference material, never loaded as skills. I copy a skill I like into `skills/` and make it my own, and an agent keeps the references up to date and tells me when upstream has ideas worth bringing in.

The rules are in [`AGENTS.md`](AGENTS.md), so any agent follows them. The update itself is the [`update-skills`](skills/update-skills/SKILL.md) skill: `/update-skills` pulls every source and proposes upstream changes to my skills, with the reasons I might want each one. Licenses that come with a vendored source stay with that source.
