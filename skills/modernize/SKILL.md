---
name: modernize
description: Bring an old PR up to date, or decide it should go. Use when asked to rebase a PR, revive one that has fallen behind its base, or "modernize".
---
<!-- upstream: vendor/tstack/skills/modernize @ 11e37a74d0a6868c121cd0910ab2b3bd9873b92a -->

# Modernize

Modernize the idea, not just the branch. A clean rebase doesn't prove that the PR still belongs in the product.

## Guardrails

- Fetch the latest of the PR's branch, its base branch and any other branch the work relates to before you start.
- Treat changes already in the worktree as the owner's. Work in a disposable worktree when the active one is dirty or in use.
- Modernizing covers rebasing and updating the PR's own branch. Merging, closing, changing the base branch and widening the scope stay with the owner.
- Push a rebased branch only with `git push --force-with-lease=<branch>:<sha>`, pinned to the head SHA you recorded before the rebase.
- Post a PR comment only when asked, following `babysit-pr`'s **Comments** rules.

## Establish the PR's intent

Resolve the PR and record its URL, state, base, head repository and branch, current head SHA, author, checks and review state. Read the title, body, linked issues, commits, review threads and the whole diff. State the smallest coherent goal the PR was trying to reach before you judge how it reaches it.

Fetch the PR's actual base branch, usually `main`, and its head. Record the merge base, so you can compare the original PR and the base's later changes separately.

## Check what changed around it

Read the commits and diffs that landed on the base since the PR diverged. Search merged and open PRs when titles, code paths or behaviour suggest a replacement or a competing implementation.

Look beyond overlapping lines:

- Has the same user-facing problem already been solved?
- Did APIs, types, schemas, dependencies or architectural boundaries change?
- Do both sides now claim the same behaviour or invariant?
- Was the code being changed deleted, moved or deliberately simplified?
- Would landing the PR bring back an old behaviour, or make two ways to do the same thing?
- Is the original benefit still worth what it costs to maintain?

A PR with no Git conflicts can still be out of date.

## Choose a disposition before pushing

- **MODERNIZE**: the goal is still useful and the implementation is still the right shape. Rebase, resolve conflicts, test and update the branch.
- **REWORK**: the goal is still useful, but a mechanical rebase would keep the wrong implementation. Describe the smallest credible rewrite, then stop before pushing unless the owner already asked for that rework.
- **CLOSE**: the PR is superseded, obsolete, heading the wrong way or no longer worth its cost. Cite concrete evidence and stop, without rebasing it. Closing is hard to undo, so the PR stays open for the owner to close.

Be willing to recommend CLOSE. Age alone isn't evidence, and sunk effort isn't a reason to keep a PR alive.

## Rebase without losing intent

For MODERNIZE:

1. Create a local branch or disposable worktree at the recorded PR head.
2. Rebase its commits onto the freshly fetched base.
3. Resolve each conflict by the PR's intent and the base's newer invariants. If a conflict shows a product or architecture disagreement, stop and reconsider the disposition.
4. Compare the commit series before and after the rebase with `git range-diff`, and read the final diff. Confirm no intended behaviour disappeared and no behaviour the base already has came back.
5. Run the repo's focused checks for the touched area. Tell real failures from ones that were already there or come from infrastructure.
6. Push with the pinned lease. If the lease fails, someone else pushed: fetch and reassess.

The PR stays unmerged.

## Report

Lead with MODERNIZE, REWORK or CLOSE and the reason. Then summarize:

- the meaningful changes on the base;
- conceptual conflicts, or that you found none;
- the rebase and push result, if you did them;
- the checks you ran and their results;
- the remaining decision or work, with a link to the PR.

For CLOSE, and for a REWORK the owner hasn't asked for, report `BLOCKED` with the decision, the options and your recommendation, to whoever started you.

Keep observed facts apart from judgement. Say what you couldn't verify.
