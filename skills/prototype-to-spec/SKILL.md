---
name: prototype-to-spec
description: Turn a finished vibe prototype branch into a spec and publish it to the project issue tracker, taking the prototype's ideas, not its code. The branch stays unmerged.
argument-hint: "The vibe-prototype branch (default: the current branch)"
disable-model-invocation: true
---

# Prototype to spec

I've vibe coded a prototype with `vibe-prototype` and I'm happy with it. Turn what it shows into a spec for the real build. This is `to-spec` with the prototype branch as its source in place of the conversation, so read `../to-spec/SKILL.md` now: its process, template and publishing apply here, with the changes below.

Take the **ideas**, not the implementation. The prototype's code was never meant to be correct; it's just the ideas thrown together. The spec carries its features, interfaces and behaviour. The real build gets its own design, from the real codebase.

## 1. Find the branch

Use the branch I named, or the current branch if I named none. It should be a `vibe-prototype/` branch; if it isn't, ask me whether it's the right one. Find where it left the default branch, with `git merge-base`.

## 2. Read the final prototype

Work out what the prototype does at the tip of the branch:

- **Read the code** in the diff from the merge base to the tip. That diff is the prototype.
- **Run it** if that's practical, from a separate worktree so my checkout stays where it is. Try each feature and interface the way a user would.
- **Read the log.** Commit messages show what I tried, and what I tried and dropped.

You're done when you can list every feature, every interface (screens, commands, endpoints, data shapes a user sees) and the behaviour of each, as it stands at the tip. That list is the source for the spec, in place of the conversation `to-spec` reads.

## 3. Write the spec

Follow `to-spec`'s process, with these changes:

- **Explore the real codebase on the default branch**, not the prototype branch. The real build starts from there.
- **User stories come from the list in step 2.** Every feature and interface the prototype kept gets its stories.
- **Implementation Decisions come from the real codebase and my answers**, never from how the prototype built something. `to-spec`'s prototype-snippet exception covers only an interface or data shape I settled on while trying the prototype, as the decision it encodes.
- **Out of Scope** lists the ideas the log shows I tried and dropped.
- **Further Notes** lists what the prototype faked or skipped (hard-coded data, missing error paths, stubbed services), as open questions for the real build to settle. Don't fill them in from the prototype.
- **Link the branch** at the top of Further Notes: its name and its URL on the remote. If it isn't on the remote yet, ask me before pushing it.

Then do `to-spec`'s trim pass, and publish it to the issue tracker with the `ready-for-agent` label, as `to-spec` says.

## 4. Leave the branch alone

The branch stays unmerged and undeleted: the spec links to it as the record of what I tried. Give me the spec's link, and the next step in its own code block:

```
/to-tickets <the spec's link>
```
