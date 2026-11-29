# Reference sources

Other people's skill repositories, vendored here as git subtrees for reference. Nothing under `vendor/` is loaded as a skill. See [`AGENTS.md`](../AGENTS.md) for how these are added, updated and used.

`git subtree` doesn't record where a subtree came from, so this table is the record. Every directory under `vendor/` (other than this file) must have a row here.

| Name | URL | Branch |
| ---- | --- | ------ |
| cursor-plugins | https://github.com/cursor/plugins | main |
| tstack | https://github.com/t3dotgg/tstack | main |
| mattpocock | https://github.com/mattpocock/skills | main |
| ub-mode | https://github.com/unclebob/ub-mode | master |
| addyosmani | https://github.com/addyosmani/agent-skills | main |

Notes:

- `cursor-plugins` is the canonical home of Poteto's pstack, at `pstack/` (skills under `pstack/skills/<name>`). The rest of that repository is other plugins, kept only because subtree can't vendor a single folder.
- `ub-mode` is a single skill with `SKILL.md` at the repository root, so its upstream comment has no path: `<!-- upstream: vendor/ub-mode @ <sha> -->`.

<!-- Add one row per source, e.g. | example | https://github.com/owner/repo | main |
     Name is the directory under vendor/, so the subtree lives at vendor/<name>/. -->
