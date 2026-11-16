---
name: record-philosophy
description: Record my stances on how I work, and my reasons for them, in the stack's PHILOSOPHY.md so I don't have to repeat them. Use whenever I state a preference, principle or decision about my workflow, my skills or how agents should work with me, and give or imply a reason; when I change my mind about one I stated before; or when I ask to record or update my philosophy.
---

# Record philosophy

`PHILOSOPHY.md`, at the root of my skills repository, holds what I think about how I work and why. Keep it current from what I tell you, so the next agent knows it without asking me again.

It records **my** thinking only. Never write a stance or a reason I didn't give you, and never tidy my reasoning into something I didn't say.

## What belongs in it

A stance on how I work: my workflow, my skills, how agents should work with me, what I value in tools and sources. For example: "agents suggest the architecture, I decide it", or "I build on Matt Pocock's skills because his philosophy is closest to mine".

What doesn't:

- Decisions about one project's design. Those go in that project's ADRs, through `domain-modeling`.
- Instructions you can read from a skill already. Record the reason behind the instruction, not the instruction again.
- Passing remarks with no stance in them.

## Find the file

The file is `PHILOSOPHY.md` at the root of the repository this skill lives in, the one with `skills/` and `AGENTS.md`.

- If the working directory is that repository, use it.
- If not, ask me once in this session where my clone is.
- If no clone is reachable here, collect the entries anyway and give them to me at the end of your reply as a block to paste in later.

## Record an entry

Do this as soon as I state a stance, without waiting to be asked. Recording it never blocks the work you're doing.

1. **Read the file first.** Find the topic it belongs under, and any entry that already covers it.
2. **Match it to what's there:**
   - **Already recorded**: if I gave a new reason, add it to that entry's **Why**. Otherwise leave it.
   - **New**: add an entry under the right topic. Start a new `##` topic only if none fits.
   - **Changed**: I've said something that contradicts an entry. Write the new entry, then move the old one under **Superseded** at the bottom, adding `Superseded <date>: <what replaced it and why>`. Never delete an old view.
3. **Write the entry** in this shape:

   ```markdown
   ### <the stance, in one sentence>

   - **Why:** <my reasoning, in my words; quote me where you can>
   - **Since:** <YYYY-MM-DD>
   - **Replaces:** <the old stance, only if it changed one>
   ```

   If I didn't give a reason, write `- **Why:** not stated yet` and ask me for it once, at the end of your reply.

4. **Tell me what you recorded**, in one line per entry at the end of your reply, with what it replaced if anything. If I say it's wrong, fix or remove it.

Commit the change on its own, or with the work it came from, with a message that names the stances.

## Keep it readable

- One stance per entry. Split a long one.
- Write the stance as I'd say it, in plain words. Follow `unslop`.
- Keep entries under topics, newest last within each topic.
