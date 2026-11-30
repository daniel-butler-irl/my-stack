---
name: vibe-prototype
description: Vibe code a whole prototype on its own branch, by feel, with no tests or gates, to see how features and interfaces feel before anything is specced. The branch is never merged; its output is a spec from /prototype-to-spec.
argument-hint: "What do you want to try?"
disable-model-invocation: true
---

# Vibe prototype

I want to vibe code a prototype: try things by feel and see how different features and interfaces sit with me, before anything is specced. We're making it up as we go, with no hard question to answer. It's just trying stuff by vibes.

This is not `prototype`, which builds throwaway code to answer one specific design question. Here there is no question, just the whole idea, built fast so I can feel it.

## The branch is never merged

The prototype lives on its own branch, `vibe-prototype/<name>`, and stays there. Its code is never used: the implementation isn't meant to be correct, it's just the ideas thrown together. What comes out of it is a spec, written by `/prototype-to-spec`, and the real build starts from that spec.

If I ask to merge the branch, open a pull request from it into the main branch, rebase or cherry-pick its commits onto real work, or copy its code into another branch, warn me first: the code was never meant to be correct, and the way forward is the spec. Do it only if I still want it after the warning.

## 1. Start the branch

1. Pick a short kebab-case `<name>` from what I want to try. Ask only if nothing fits.
2. Create `vibe-prototype/<name>` from the repo's default branch, and switch to it. If I'm already on a `vibe-prototype/` branch, carry on there instead.
3. Tell me the branch name and that it is never merged.

## 2. Build by vibes

Build the whole thing, quickly, so I can try it:

- **Fill the gaps with the first thing that feels right.** Make up data, names and flows as you go; I'll tell you when something feels off.
- **No tests, no TDD, no quality gates, no polish.** Error handling only where it keeps the prototype running. Hard-coded data is fine.
- **Trivial to run.** One command or one file to open. Tell me what it is every time it changes.
- **Commit freely** to the branch, after each change, with a short message saying what you tried.

The repo's gate and comment hooks will still report on this branch. Those reports are for real work: read past them and carry on. Keep to any hook that blocks a push to the main branch.

If a hook blocks a commit, or blocks you from finishing, stop and ask me what to do. Leave the hook as it is, and never get round it with `--no-verify` or any other workaround.

## 3. Iterate on how it feels

Show me what you built, then ask how it feels. Keep each round short: what changed, how to run it, and a question or two about the parts you're least sure I'll like.

- When I'm unsure between two ways of doing something, build both, switchable, so I can feel the difference.
- When I drop an idea, take it out and say so in the commit message, so the history shows what I tried and dropped.
- Follow where I want to go next. Suggest things to try when you see them, and let me pick.

## 4. Hand it on

The prototype is done when I say I'm happy with it. Make sure everything is committed, then tell me:

- the branch name, and that it stays unmerged;
- the next step, in its own code block:

  ```
  /prototype-to-spec vibe-prototype/<name>
  ```
