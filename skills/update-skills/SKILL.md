---
name: update-skills
description: Pull the latest version of every vendored reference source, find what changed upstream in the skills mine started from, and propose updates to my skills with the reasons I might want each one. Use when I ask to update the skills or references, or to check for upstream changes.
disable-model-invocation: true
---

# Update skills

Bring upstream ideas into my skills without losing my own edits.

Run this from the root of my skills repository. The rules in its `AGENTS.md` still apply: never edit `vendor/` by hand, always use `--squash`, and never overwrite my skills with upstream text.

## 1. Check the starting point

The working tree must be clean. If it isn't, stop and tell me what's uncommitted.

## 2. Pull every source

For each row in `vendor/SOURCES.md`:

```bash
git subtree pull --prefix=vendor/<name> <url> <branch> --squash -m "Update vendor/<name> from upstream"
```

If a pull fails, note it and carry on with the other sources.

When all pulls are done, tell me in a few lines:

- which sources moved and which were already up to date
- any pull that failed, and the error
- any directory in `vendor/` with no row in `SOURCES.md`, or a row with no directory

## 3. Find the changes for each skill

Skills without an upstream comment are mine alone. Leave them out.

For each `skills/*/SKILL.md` with an upstream comment, take `<source>`, `<path>` and `<sha>` from it:

```
<!-- upstream: vendor/<source>/<path> @ <sha> -->
```

If the skill is at the root of the upstream repository, the comment is `vendor/<source> @ <sha>` and `<path>` is empty. Use `<sha>:` and `HEAD:vendor/<source>` in the diff below.

1. Find the upstream commit the subtree is at now (`<new-sha>`):

   ```bash
   git log -1 --grep='^git-subtree-dir: vendor/<source>/*$' --format=%b | sed -n 's/^git-subtree-split: //p'
   ```

2. Diff the upstream skill from `<sha>` to now:

   ```bash
   git diff "<sha>:<path>" "HEAD:vendor/<source>/<path>"
   ```

   `<sha>` is an upstream commit, and the pull in step 2 fetched it. This compares upstream with itself, so my own edits never show up as changes. It covers the whole skill directory, so new or changed reference files and scripts count too. If git can't find `<sha>`, upstream rewrote its history: tell me instead of guessing.

Sort each skill into one of:

- **Up to date**: `<new-sha>` equals `<sha>`. Skip it.
- **Unchanged**: the source moved, but the diff is empty. Record `<new-sha>` (step 7) and don't raise it with me.
- **Moved or removed**: `<path>` no longer exists upstream. Tell me and ask what to do.
- **Changed**: the diff has content. It goes in the proposal.

## 4. Propose the updates

Read my current skill before you write anything, so you know what it already does and how I've changed it.

For each changed skill, list the upstream changes as ideas, not diffs. An idea is something like a new step and what it's for, a changed trigger or description, removed or replaced guidance, or a new reference file, script or example. For each idea, give:

- **What changed**: the idea in one or two sentences, in plain words.
- **Why I might want it**: the problem it solves or what it improves, and how that fits the way my skill works. Be concrete: name the step or situation in my skill it would affect.
- **Why I might not**: if it conflicts with something I wrote on purpose, adds weight for little gain, or only suits upstream's setup. Leave this out if there's no real reason.
- **Already covered?**: yes, partly or no, with where in my skill.
- **Fits my philosophy?**: check it against `PHILOSOPHY.md`. If it conflicts with a stance, name the stance. Recommend skipping it, or say it's my call whether the stance should change.
- **Recommendation**: take it, skip it, or my call, in one line.

Put wording-only and formatting-only changes in a single line at the end of the skill's section, or leave them out.

Number the ideas across all skills so I can answer with something like "1, 3 and 5".

End with a short summary: how many skills had changes, how many ideas in total, and which ones you recommend.

## 5. Wait for my answer

Don't change any skill until I answer.

## 6. Merge the ideas I pick

For each idea I pick, work it into my skill in my own wording and structure:

- Add or adjust only what the idea needs. Keep everything else as it is.
- Write it the way the rest of my skill is written. Never paste upstream's text or replace whole sections.
- If an idea conflicts with something I wrote, ask me instead of choosing.
- If I take an idea that conflicts with a stance in `PHILOSOPHY.md`, ask me why, and record the change with `record-philosophy`.
- If I pick nothing for a skill, don't change its content.

## 7. Record the new sha

Update `<sha>` in the upstream comment of every skill you processed to `<new-sha>`, even if I declined every change. Otherwise the same changes come back next time.

## 8. Commit

`git subtree pull` commits the pulls itself. Commit each skill update separately, with a message that names the skill and the ideas merged in, or says the changes were reviewed and declined.

For each skill that took ideas, add a line under `## Unreleased` in `CHANGELOG.md` saying what changed for me. Skills where only the sha moved don't need one.

Then tell me what was committed.
