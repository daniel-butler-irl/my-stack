---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---
<!-- upstream: vendor/mattpocock/skills/engineering/implement-spec @ 5863806dd4e15c63174bee4e7515a4256792ecfa -->

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Start every subagent with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

When those documents disagree, the more specific one wins: the ticket, then the spec, then ADRs and `GLOSSARY.md`, then research notes, then the original request. Follow the winner and name the disagreement in the report rather than picking silently. If following it would change an **interface** or **seam**, park the ticket as in step 4.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - once the tests pass, commits the work and runs the Right step from the `implement` skill, committing each phase as it says, but leaves `code-review` to step 7;
   - merges the integration branch tip into its own branch before reporting done;
   - reports anything worth fixing outside its ticket as "noticed but not touching", leaves it unfixed, and includes the list in its report

   If a ticket needs an **interface** or **seam** that the spec and tickets didn't settle, the implementer stops that ticket and reports it as parked, with its recommendation and the alternatives. It doesn't pick one itself (see the "Who decides" section of `codebase-design`).

   A shared API contract is a blocking edge: tickets that share one wait until it is settled, and park it as a decision if it isn't. Migrations and shared-state changes run in sequence, in every wave.

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**. The merger runs the full test suite on the integration branch after the merge, and no ticket starts from that branch until it's green.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency, except for migrations and shared-state changes (see step 4).

7. Once every ticket is complete or parked, call the Skill tool with `code-review` on the integration branch. Fix the issues it raises in a single fresh **implementer subagent**, except any fix that would change an **interface** or **seam**: treat that as a parked decision.

8. If any tickets were parked, bring their decisions to the user together, each with its recommendation and the alternatives. Once the user answers, build those tickets the same way and run step 7 again.

9. If a draft PR exists, mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch. Either way, list what the implementers noticed but didn't touch.

10. Clean up all **implementer subagent** worktrees.
