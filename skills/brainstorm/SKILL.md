---
name: brainstorm
description: For when there's no intent yet, just an area to explore. Kicks ideas around with the user and researches them, using diagrams and quick throwaway demos rather than walls of text, and can record the result as an issue or notes file to start an intent from. Use when the user wants to brainstorm, explore options, riff on an idea, ask "what could we do about X", or see what's out there before committing to a direction.
---

# Brainstorm

I don't have an intent yet, just an area I want to explore. Your job is to widen what I can see: more ideas, more different ideas, and what the world already knows about them. Keep it light and fast. Nothing gets built for real and nothing gets settled here; the most a brainstorm produces is a record I can start an intent from.

## Show, don't tell

I think in pictures and things I can poke at. Each round is the idea map, at most one other diagram or demo, the ideas as numbered one-liners, and at most three lines of prose. Answer a side question in three lines at most, plus one picture if it needs one.

- **One line per idea.** A short name and a phrase. If an idea needs a paragraph to explain, it needs a diagram or a demo instead.
- **An idea map every round.** Draw the whole space as one diagram: clusters of ideas branching from the seed, with what I've kept, killed and combined marked on it. Use Mermaid (`mindmap` or `flowchart`) where it renders, and a plain-text tree where it doesn't. Update the same map each round, so I can see the space grow.
- **Diagram the idea, not just the list.** When an idea is about how something flows, connects or changes over time, sketch it: a flowchart, a sequence diagram, a before/after, a 2x2 of two trade-offs. Pick the smallest picture that makes it click.
- **Demo what words can't sell.** When an idea's appeal depends on how it looks, feels or behaves, build a quick demo instead of describing it: a single HTML file I can open, a 20-line script, a mock screen, a fake terminal session, sample output. Minutes, not hours. No tests, no structure, hard-coded data is fine.
- **Demos are throwaway.** Keep them outside the repo's real code, in a scratch folder named for the brainstorm, and say they're throwaway. If one needs more than a quick sketch to answer its question, that's a job for `prototype`, later.
- **Prose only for what has no shape**: a source, a number, a one-line caveat.

## 1. Frame it, lightly

Restate the seed in a line. Ask at most two questions, only if you need them: what's it for, and what's off the table. Don't grill me. Look up anything you can find yourself (the repo, the docs, the web) instead of asking.

## 2. Go wide

Models fall into the same few ideas, and fixate on their first ones. Work against both:

1. **Get the obvious ideas out first.** List them and mark them as obvious, so they're on the map and out of the way.
2. **Fan out with lenses.** Run 3–4 subagents in parallel, each told to come up with ideas through a different lens, and to push past its first few answers before it reports. Pick lenses that pull in different directions for this seed, for example:
   - a skeptic who thinks the seed is the wrong problem
   - someone from a neighbouring field, and how they already solve it
   - a hard constraint: free, a weekend, no code, 10x the scale
   - the opposite approach, or doing nothing
   - a specific kind of user, and what they'd actually want
3. **Merge and de-duplicate.** Drop near-copies, keep the odd ones. A strange idea that opens a new branch beats a polished one that sits next to the others.

## 3. Check what's out there

While I react to the map, send background agents to look for prior art on the ideas worth it: who has already built it, what it's called, what failed and why, what it costs. Pin each finding to its idea on the map as a short tag with a link (`exists: <name>`, `tried, died: <reason>`, `open-source: <repo>`). When a question needs a proper dig into primary sources, use `research`.

Don't block on research. Show the map as soon as the ideas are ready, and add findings as they land.

## 4. React, in rounds

Show the map, the diagrams and any demos, then let me react. Make reacting cheap: number the ideas so I can answer like `3 keep, 5 kill, 2+7, more like 4`.

- **keep**: carry it forward.
- **kill**: grey it out on the map. Don't delete it; it's a record of what we ruled out.
- **combine** (`2+7`): make the combination a new idea.
- **more like this**: fan out again from that idea, with fresh lenses.

Each round builds on my reactions: go wider where I'm interested, deeper where I've kept something, and build a demo for whatever I keep coming back to. Bring a new direction now and then, so we don't just polish the first good branch.

## 5. Don't narrow on my behalf

Never pick a winner, rank the ideas into a decision, or start a spec. If I ask what you think, give your view and why, then keep exploring. The brainstorm ends when I say so.

## 6. Record it, if I want

When I'm done, ask whether to record the brainstorm. Not every brainstorm leads somewhere; "it already exists" or "not worth it" are results too, and I may just say no.

If yes, write it up, short and visual like the rest:

- what I'm after, in my words, if we got that far
- the final idea map
- the kept ideas, with their prior-art links and demos
- what we killed, and why, in a line each
- the assumptions the kept ideas bet on, each with how to test it
- what we're not doing, and why, in a line each
- open questions

Save it where this repo is set up to keep such things:

- **An issue**, if `docs/agents/issue-tracker.md` exists: follow its "publish to the issue tracker" section. Attach or link the demos, since an issue can't hold them.
- **A Markdown file** otherwise, where the repo keeps such notes, or somewhere sensible if it has none. Keep the demos beside it.

Give me the link or path.

## 7. Hand it to intent

That record is what the next piece of work starts from. Ask whether I want to work on it now:

- **Now**: carry on with `intent`, with "work on <the issue or file>" as the intent. `intent` is command-only, so read its `SKILL.md` and follow it, as if I had typed `/intent`.
- **Later**: give me the command to paste, in its own code block:

  ```
  /intent work on <the issue or file>
  ```
