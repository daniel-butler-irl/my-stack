---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---
<!-- upstream: vendor/mattpocock/skills/engineering/implement @ 5863806dd4e15c63174bee4e7515a4256792ecfa -->

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Subtract before you add: remove what this change makes dead or redundant, such as code it leaves unreachable, wrappers with one caller, and guards inside a seam that the spec doesn't ask for. Commit the removal first.

When the work is the same edit in many places, build the lever: do the first one by hand, then write a script or codemod for the rest, and check that it reproduces your hand-done one.

Call the Skill tool with "tdd" where possible, at pre-agreed seams. If the work needs an interface or seam that the spec or ticket didn't settle, don't pick one: park that part, finish the rest, and bring the decision to the user with your recommendation and the alternatives (see the "Who decides" section of `codebase-design`).

Write comments only from the keep list: legal or license headers, doc comments that define a public API contract, behaviour forced by something external we can't change (vendor, platform, protocol), and issue or RFC links. When unsure, leave it out.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, call the Skill tool with "code-review" to review the work.

Commit your work to the current branch.
