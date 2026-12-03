---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---
<!-- upstream: vendor/mattpocock/skills/engineering/implement @ fe3b143d813e0d9f0b22531e4e4c5f239745d643 -->

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Subtract before you add: remove what the spec already makes dead or redundant, such as code it leaves unreachable, wrappers with one caller, and guards inside a seam that the spec doesn't ask for. Commit the removal first.

When the work is the same edit in many places, build the lever: do the first one by hand, then write a script or codemod for the rest, and check that it reproduces your hand-done one.

Call the Skill tool with "tdd" where possible, at pre-agreed seams. If the work needs an interface or seam that the spec or ticket didn't settle, don't pick one: park that part, finish the rest, and bring the decision to the user with your recommendation and the alternatives (see the "Who decides" section of `codebase-design`).

If you notice something worth fixing outside the ticket, report it as "noticed but not touching" leave it unfixed, and list it for the user in your final reply.

Write comments only from the keep list: legal or license headers, doc comments that define a public API contract, behaviour forced by something external we can't change (vendor, platform, protocol), and issue or RFC links. When unsure, leave it out.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Verify against the real artifact: run the feature, read the actual value, inspect the diff. A self-report or "it compiles" isn't verification. Give each check a verdict of VERIFIED, NOT VERIFIED or INCONCLUSIVE; INCONCLUSIVE is never a pass.

If the repo has a `verify-<app>` skill and the change reaches a feature in its map, prove that feature in the real app with that skill.

Once the tests pass, commit the work in `feat:` or `fix:` commits. Then, before the review, run the Right step:

1. Subtract what the new code left dead or redundant.
2. Run the repo's gates with `scripts/gates --changed`. If the repo has no `scripts/gates`, skip this.
3. Refactor with the tests still green.

Commit the Right step in `refactor:` or `chore:` commits, with the tests unchanged since the work's commits, so a reviewer can see it kept the behaviour the same.

Then call the Skill tool with "code-review" to review the work, and commit its fixes.

Commit everything to the current branch.
