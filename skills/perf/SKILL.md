---
name: perf
description: "Make code faster or leaner with every change tied to a measurement. Use when something is slow or uses too much memory, or to push one metric toward a target over many attempts (a hillclimb)."
---
<!-- upstream: vendor/cursor-plugins/pstack/skills/poteto-mode @ e1cc03121a0e71129a4fb730d7c5528a0a3e43c8 -->

# Perf

You own the measurement story. Tie every change to a measurement: source code is where hypotheses come from, and only a measured run proves a win. Vet the baseline, the harness and every later number with `benchmark-checklist` before you plan from it or report it.

Pick the mode:

- **One-off fix**: something is slow and should stop being slow.
- **Hillclimb**: sustained improvement of one measurable thing against a target, over many attempts.

Pushing, opening a PR and anything outside the repo wait for the owner, in either mode.

## The performance mantras

Try fixes in this order, cheapest first:

1. Don't do it. Stop work whose result nothing uses rather than cheapening it.
2. Do it, but don't do it again.
3. Do it less.
4. Do it later.
5. Do it when they're not looking.
6. Do it concurrently.
7. Do it cheaper.

## One-off fix

1. **Baseline.** Build one repeatable command that reproduces the slowness on a realistic workload, and capture its baseline with a profile or trace. Vet the baseline with `benchmark-checklist`.
2. **Find the cause.** Ground each hypothesis in the profile and the code it points to. Don't claim a perf ceiling without running it first. When the profile doesn't name the cause, find it with `diagnosing-bugs`.
3. **Fix.** Plan the fix from the profile, walking the mantras in order; when an earlier mantra meets the target, stop. A fix that changes a public interface or seam is the owner's decision: bring it with your recommendation. Make the change with `tdd` when it changes what code does; otherwise the existing tests are the gate and stay green. Measure each attempt before trying the next.
4. **Post-fix measurement.** Run the same command, vet it with `benchmark-checklist`, and compare against the baseline. An inconclusive result, or one measured on the wrong surface, is not a pass: flag it. A result `benchmark-checklist` shows is within noise, or a gain that turned a test red, is a revert; an inconclusive one is flagged, not kept.
5. **Record it.** Cite the measurement in the commit, and as the one primary number in the PR body when `pr` writes one. When the repo shows a signal for a gate, offer one through `gates` to guard the metric the user feels.

**Reply:** baseline number, post-fix number, delta, and where the raw runs are.

## Where to start hypotheses

Common causes to test against the profile, not to assume:

- **Backend queries**: read the plan (`EXPLAIN ANALYZE`) before adding an index, and revert an index that didn't change it.
- **Caches**: the key includes everything that varies the result, such as the viewer, and the acceptable staleness is stated.
- **Pool exhaustion**: diagnose it (every endpoint slow at once, time spent waiting for a connection) before resizing the pool.
- **Frontend**: look for main-thread blocking, oversized bundles and images, and layout shifts before tuning anything; label field and lab numbers as `benchmark-checklist` says.

## Hillclimb

One change, one measurement, keep or revert. Never stack untested changes, and never claim a win from reading the code.

1. **Ground the workload, then fix the goal.** Trace the target, and name the realistic workload dimensions that move the result (data size, history, state, concurrency). Pick a case that reproduces the complaint; if none does, fix the repro before climbing. Then fix one metric, the direction that counts as better, and a checkable **stop predicate** that pairs a target with a minimum number of attempts, so a lucky early win can't end the run ("at least 50% better than baseline, and at least 10 attempts"). Use the owner's numbers when given; otherwise propose them and agree them with the owner before step 2.
2. **Build the harness, prove it, freeze it.** Run contrasting realistic workloads and confirm the target case reproduces the symptom while easier cases separate as expected; if the harness can't tell them apart, revise the workload or metric. Make it print its error count and a count of the work done, so every later run checks `benchmark-checklist` questions 4 and 7 for free. Vet it with `benchmark-checklist`, then freeze it: one repeatable command that emits the metric as the median of enough runs to clear the noise. Record the baseline metric and a green run of the regression gate (the tests that must keep passing) before any change.
3. **Open the decision log.** A plain `decision.tsv` at the repo root with the header `id	hypothesis	change	before	after	delta	tests	verdict	note`, one row per attempt. Keep it out of every commit by adding it to `$(git rev-parse --git-path info/exclude)`. Read it before each attempt.
4. **Ground each hypothesis** in the workload and architecture from step 1, so it names a specific mechanism ("defer X off the boot path because it blocks first paint"), not "try memoizing something". For a perf metric, order hypotheses by the mantras; borrow their order, not the one-off fix's stop rule.
5. **Loop, one hypothesis per attempt:**
   - Make one change, scoped to that hypothesis.
   - Measure before and after with the frozen harness, and run the regression gate.
   - Keep it only when the metric moves past the noise and the gate stays green. Otherwise revert it in full; a tweak that "might help" is reverted.
   - Commit each kept change on its own, staging only the files it touched (`git add <files>`, never `-A`).
   - Log the row, kept or reverted.
6. **Push past the first plateau.** On a stall, or several reverts in a row, pivot category, combine near-misses, re-read the source, or try something more radical before concluding the hill is climbed. Correctness and simplicity outrank the number: revert a win that breaks behaviour, and keep a simplification that holds the number.
7. **Stop when the predicate is met**, or when the remaining ideas are marginal and not worth their cost. Never relax the predicate to meet it, and keep going while cheap untried hypotheses remain. When you're stuck, bring it to the owner with the log instead of spinning.
8. **Hand over** the kept commits in the order they landed. When a PR is wanted, `pr` writes its body.

**Reply:** the metric and target, baseline to final with the percent delta, attempts run (kept and reverted), each kept change on one line, the `decision.tsv` path, and the best idea you'd try next.
