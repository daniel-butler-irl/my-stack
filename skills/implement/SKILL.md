---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---
<!-- upstream: vendor/mattpocock/skills/engineering/implement @ 5863806dd4e15c63174bee4e7515a4256792ecfa -->

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Call the Skill tool with "tdd" where possible, at pre-agreed seams. If the work needs an interface or seam that the spec or ticket didn't settle, don't pick one: park that part, finish the rest, and bring the decision to the user with your recommendation and the alternatives (see the "Who decides" section of `codebase-design`).

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, call the Skill tool with "code-review" to review the work.

Commit your work to the current branch.
