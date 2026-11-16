# Changelog

The version of this skill stack, and what changed in each release. See [`AGENTS.md`](AGENTS.md) for how it's kept up to date and how a release is cut.

## Unreleased

- brainstorm: new skill for kicking ideas around without deciding anything. It fans out with subagents through different lenses to avoid same-y ideas, researches prior art in the background, and shows everything as an idea map, diagrams and quick throwaway demos instead of walls of text.
- intent: sends "let's brainstorm" intents to `brainstorm` before sizing anything.

- intent: new skill, the entry point to the workflow. Tell it what you want to achieve, at any size; it plays back what it understood and checks with you (grilling you first if the intent is unclear), then drives the work through whichever skills it needs, leaves every design decision to you, and gives you the exact command to paste for any skill it can't run.

## 0.1.0 - 2026-11-16

- First versioned release of the stack: code-review, codebase-design, diagnosing-bugs, domain-modeling, grill-with-docs, grilling, handoff, implement, implement-spec, pr, prototype, research, retro, setup-matt-pocock-skills, tdd, to-spec, to-tickets, update-skills and wayfinder.
- Releases: the stack has one version, recorded here and published as a `v<version>` tag and GitHub release.
