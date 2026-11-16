# Changelog

The version of this skill stack, and what changed in each release. See [`AGENTS.md`](AGENTS.md) for how it's kept up to date and how a release is cut.

## Unreleased

- writing-for-agents: new skill, from Matt Pocock. The style guide for writing skills and agent instruction files, which `retro` already loads.
- blast-radius: new skill, from pstack. Finds what a change could break outside its diff and proves the one fact its safety rests on by running real code.
- correct: new skill, from pstack. Finds the mistakes agents keep repeating in a repo and makes each impossible, preferring architecture, types, lints and tests over docs.
- unslop: new skill, from pstack. Cuts AI tells from any writing.
- intent: routes "what could this break", repeated corrections and cleaning up AI-sounding writing to `blast-radius`, `correct` and `unslop`.
- brainstorm: new skill for when you have no intent yet, just an area to explore. It fans out with subagents through different lenses to avoid same-y ideas, researches prior art in the background, shows everything as an idea map, diagrams and quick throwaway demos instead of walls of text, and can record the result as an issue or notes file to start `/intent` from.
- intent: sends "let's brainstorm" requests to `brainstorm` instead of sizing them, and treats a notes file you point it at, like a brainstorm's record, as the intent.

- intent: new skill, the entry point to the workflow. Tell it what you want to achieve, at any size; it plays back what it understood and checks with you (grilling you first if the intent is unclear), then drives the work through whichever skills it needs, leaves every design decision to you, and gives you the exact command to paste for any skill it can't run.

## 0.1.0 - 2026-11-16

- First versioned release of the stack: code-review, codebase-design, diagnosing-bugs, domain-modeling, grill-with-docs, grilling, handoff, implement, implement-spec, pr, prototype, research, retro, setup-matt-pocock-skills, tdd, to-spec, to-tickets, update-skills and wayfinder.
- Releases: the stack has one version, recorded here and published as a `v<version>` tag and GitHub release.
