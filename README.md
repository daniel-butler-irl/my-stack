# my-stack

My personal stack of agent skills. It writes down how I actually work so an agent can follow the same workflow.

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

Each skill lives in its own directory under `skills/`, with a `SKILL.md` file that holds the skill's name, its description (which controls when it triggers), its version and its instructions:

```
skills/
  <skill-name>/
    SKILL.md
    agents/
      openai.yaml  # optional: Codex display name and invocation policy
scripts/
  skills.py        # bump, check and release skill versions
vendor/
  SOURCES.md
  <source>/        # someone else's skill repository, for reference only
```

The skills are plain Markdown. There is nothing to build: copy a skill to wherever your agent loads skills from, or download it from a release.

## Versions and releases

Every skill has its own [semantic version](https://semver.org) in its frontmatter:

```yaml
---
name: tdd
description: ...
metadata:
  version: "1.2.0"
---
```

Any change to a skill's directory needs a version bump. Pick the part by what someone using the skill would notice:

- **major**: it works differently enough that they'd need to adapt, such as a rename, a removed step or argument, or a different output.
- **minor**: it does something new, such as a new step, reference file or trigger.
- **patch**: it does the same thing better, such as clearer wording or a fix.

```bash
scripts/skills.py bump tdd minor
```

A pull request that changes a skill without raising its version fails the `Skill versions` check. Changes to the upstream comment alone don't count.

When a new version lands on `main`, the `Release skills` workflow tags it `<skill>/v<version>` and publishes a GitHub release with the skill zipped as `<skill>-<version>.zip` and the commits since its last release. Unzip it into your agent's skills directory. `scripts/skills.py release --dry-run` shows what would be released.

## Reference skills

`vendor/` holds other people's skill repositories as git subtrees, listed in [`vendor/SOURCES.md`](vendor/SOURCES.md). They're reference material, never loaded as skills. I copy a skill I like into `skills/` and make it my own, and an agent keeps the references up to date and tells me when upstream has ideas worth bringing in.

The rules are in [`AGENTS.md`](AGENTS.md), so any agent follows them. The update itself is the [`update-skills`](skills/update-skills/SKILL.md) skill: `/update-skills` pulls every source and proposes upstream changes to my skills, with the reasons I might want each one. Licenses that come with a vendored source stay with that source.
