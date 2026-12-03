---
name: refactor
description: Restructure code without changing what it does. Use when the user asks to refactor, clean up, untangle or reshape code, or to change a module's structure while keeping its behaviour.
---
<!-- upstream: vendor/cursor-plugins/pstack/skills/poteto-mode @ ee0b0d82edfc0b352f78943a4703b7866d0f98e6 -->

# Refactor

The structure changes. The behaviour stays exactly as it is.

If the work uncovers a real bug or a missing feature, split it out: ship the structural change first against the pin, then handle the bug or feature as its own piece of work, or open an issue for it. A redesign that changes what callers see is a feature, not a refactor. If the refactor won't fit in one session, stop and say so: it needs planning as larger work.

## 1. Pin the behaviour

Trace the code you'll touch to learn what it does today, then pin that before any structure moves: a characterization test, a snapshot, or an equivalence harness that diffs old output against new. The pin covers error behaviour, side effects and their ordering as well as return values. Existing tests count when they cover the code you'll move. Type checking and linting are not a pin. Done when the pin runs green on the current code and would go red if the behaviour changed.

## 2. Name the missing structure

Say in one line what the code is missing: the structure that would encode the domain instead of scattering it across conditionals, such as a state machine for booleans that must stay in sync, a discriminated union or map for an if/else chain spread across files, or a typed model for loose parameters. The reshape must delete branches or invalid states; indirection alone doesn't count. When the shape is already clear and local, keep the boring code; the refactor may be subtraction alone.

## 3. Agree the target shape

Describe the module layout, interfaces and call graph you'd build if starting today, in `codebase-design`'s vocabulary. A target that changes an interface or moves a seam is the user's decision (see "Who decides" in `codebase-design`): bring them the target shape with your recommendation and the alternatives, and wait before moving any code. Go ahead without asking only when a spec, ticket, ADR or earlier answer already agreed that shape, or when the target stays behind an existing interface.

## 4. Subtract first

Delete dead code, collapse wrappers with one caller unless the name carries a domain concept, drop redundant validators and remove orphan references before building the new shape. Before deleting code that looks dead or redundant, read its `git blame` and history for why it exists. Don't fold unrelated logic into one function. Commit the subtraction on its own with the pin green. Ship the smallest change that reaches the target, and revert a speculative cleanup that "might help".

## 5. Reshape in small steps

Move in small steps, each ending with the pin green before the next starts. When an interface changes, migrate every caller and delete the old one in the same wave, so only the new path exists: no shims, no compatibility layers. Update tests to assert the new contract, and delete tests that only protected the old internals. Check every rename against the actual files, since renames miss uses in strings, docs and config. For the same edit in many places, do the first by hand, then script the rest and check the script reproduces your hand-done one.

## 6. Prove it on the real artifact

Run the pin and the full test suite, then check the real thing: run the program, diff old output against new, or replay a recorded baseline. Script the comparison when you can, so it reruns. "It compiles" is a proxy, not a proof. If the diff reaches beyond what you can see, use `blast-radius`.

## 7. Keep it only if it's easier to read

The measure is reader load: the layers a reader traces from a question to its answer, and the changing state they hold in their head. If the diff doesn't lower reader load somewhere, revert it.

## 8. Commit and review

Commit in order: the subtraction, then the reshape, then any cleanup, each commit green on its own, as `refactor:` or `chore:` commits. The pin's expected values stay the same throughout, so a reviewer can see the behaviour held. Then use `code-review` and commit its fixes. For a PR body, use `pr`.

Report in a few lines: the structure that changed, the pin, the proof behaviour is unchanged, where reader load dropped, and what was reverted or split out.
