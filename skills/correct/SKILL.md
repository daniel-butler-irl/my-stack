---
name: correct
description: "Find the mistakes agents keep repeating in this repo and make each one impossible. Try architecture first, then types, then a lint whose error names the fix, then a test, and write docs last. Prove each check fails on a real past mistake. Repeat this each time the user corrects you. Use for /correct."
disable-model-invocation: true
---
<!-- upstream: vendor/cursor-plugins/pstack/skills/correct @ ee0b0d82edfc0b352f78943a4703b7866d0f98e6 -->

# Correct

The user keeps correcting agents in this repo for the same mistakes. Change the repo so the next agent can't make them.

Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.

## Find the mistake classes

First, read recent commits, reverts, review comments, agent instruction files, and comments that explain workarounds. Group the mistakes into classes. A class counts once it has happened twice.

## Fix each class at the highest level that works

Architecture and types are design decisions, and those are the user's. For a class you'd fix at level 1 or 2, propose the change: the pattern you suggest, the alternatives, and why a lower level won't do. Wait for the user's answer before making it. Fixes at levels 3 and 4 go straight in.

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint or CI check whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more.
3. **Test the behavior.** Fix or delete any test that still passes when the behavior it checks breaks, or that fails when only the internals change.
4. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

When a class is about how the agent works (editing a path it shouldn't, skipping hooks, leaving debug code or comments), or a check for it should run on every edit, commit or pull request, offer it as a gate. Use the `gates` skill: it recommends the gate with this class as its signal (G1), and sets it up once the user approves.

## Fix and prove

Then fix the most frequent classes now, one commit each, once the user has agreed any architecture or type change. Prove each new check fails on a real past mistake. Run the same command locally and in CI. Exceptions go on the offending line with a reason, an expiry date, and a human's approval.

## Keep the rule table

Last, keep a table in `CODING_STANDARDS.md` that pairs each rule with what enforces it, so `code-review` checks it. Keep `AGENTS.md` and `CLAUDE.md` to a pointer at most. When the user corrects you, fix the mistake and add the rule. If the rule was already there and nothing enforces it, that's a repeat, so fix it at the highest level in the same change. Drop a rule once its mistake can't happen.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work.
