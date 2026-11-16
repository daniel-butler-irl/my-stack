---
name: update-skills
description: Pull the latest version of every vendored reference source, find what changed upstream in the skills mine started from, and propose updates to my skills with the reasons I might want each one. Use when I ask to update the skills or references, or to check for upstream changes.
disable-model-invocation: true
---

# Update skills

Bring upstream ideas into my skills without losing my own edits.

The procedure is "Updating references" in `AGENTS.md` at the root of this repository. Read it first and follow it. It has the exact commands and the rules for `vendor/`. This skill adds how to run it and how to present the proposals.

## 1. Check the starting point

- Run it from the root of this repository.
- The working tree must be clean. If it isn't, stop and tell me what's uncommitted.

## 2. Pull every source

Pull each source in `vendor/SOURCES.md` with `git subtree pull --squash`, as `AGENTS.md` says. If a pull fails, note it and carry on.

When all pulls are done, tell me in a few lines:

- which sources moved and which were already up to date
- any pull that failed, and the error
- any directory in `vendor/` with no row in `SOURCES.md`, or a row with no directory

## 3. Find the changes for each skill

For each `skills/*/SKILL.md` with an upstream comment, diff the upstream skill from its recorded sha to the new one, as `AGENTS.md` says. Look at the whole skill directory, not only `SKILL.md`: new or changed reference files and scripts count.

Sort each skill into one of:

- **Changed**: upstream changed this skill. It goes in the proposal.
- **Unchanged**: the source moved, but this skill didn't. Record the new sha quietly.
- **Moved or removed**: the path is gone upstream. Ask me what to do.
- **Up to date**: the source didn't move. Skip it.

Skills without an upstream comment are mine alone. Leave them out.

## 4. Propose the updates

Read my current skill before you write anything, so you know what it already does and how I've changed it.

For each changed skill, list the upstream changes as ideas, not diffs. For each idea, give:

- **What changed**: the idea in one or two sentences, in plain words.
- **Why I might want it**: the problem it solves or what it improves, and how that fits the way my skill works. Be concrete: name the step or situation in my skill it would affect.
- **Why I might not**: if it conflicts with something I wrote on purpose, adds weight for little gain, or only suits upstream's setup. Leave this out if there's no real reason.
- **Already covered?**: yes, partly or no, with where in my skill.
- **Recommendation**: take it, skip it, or my call, in one line.

Put wording-only and formatting-only changes in a single line at the end of the skill's section, or leave them out.

Number the ideas across all skills so I can answer with something like "1, 3 and 5".

End with a short summary: how many skills had changes, how many ideas in total, and which ones you recommend.

## 5. Wait for my answer

Don't change any skill until I answer. If I pick nothing for a skill, its content stays as it is.

## 6. Merge, record and commit

Follow steps 5 to 7 of "Updating references" in `AGENTS.md`:

- Work each idea I picked into my skill in my wording and structure. Never paste upstream's text or replace whole sections.
- If an idea conflicts with something I wrote, ask me instead of choosing.
- Update the sha in the upstream comment of every skill you processed, including ones where I declined everything.
- Commit each skill update with a message that names the skill and the ideas merged in, or says the changes were reviewed and declined.

Then tell me what was committed.
