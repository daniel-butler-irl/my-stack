# Medium

Settle the decisions, then build it.

1. *Work:* use `grill-with-docs`. Skip what you already settled in **Understand it** (`../SKILL.md`). It's done when every open decision from the playback has my answer, and `domain-modeling` has recorded the ones it keeps as glossary entries or ADRs.
2. *Work:* when we've reached a shared understanding, check the size again. If it won't fit in one session after all, carry on with **Large** (`large.md`) from `to-spec`.
3. *Work:* build it, with `tdd` if it changes what code does, directly if it doesn't.
4. *Right:* if it changed what code does, run `implement`'s Right step on it.
5. *Right:* if the repo has a `verify-<app>` skill and the change reaches a feature in its map, use it to prove that feature in the real app.
6. *Right:* use `code-review`. With no issue to review against, give it the outcome we agreed, in a few lines, as the spec. Fix what it finds as its **Fixing findings** step says, except a fix that would change an interface or seam: bring that to me as a suggestion.
7. *Right:* if the diff reaches beyond what you can see, or I said I don't trust it, use `blast-radius`.
8. *Practice:* commit each phase separately, as `implement` does.
