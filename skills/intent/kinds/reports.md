# Reports

A report checks things; it doesn't change them.

- Find how the project runs and how it's already tested before you build anything new. Use its own tools first: its `verify-<app>` skill if it has one, then its e2e suite, its scripts, its dev server. Drive a browser with the project's e2e tool, or Playwright if it has none.
- Split a big check by area, and run the areas in parallel subagents.
- Don't fix what you find. Each finding goes in the report, and at the end you ask me which to open as issues.
- Save the report as a Markdown file where the repo keeps such notes, with screenshots beside it. Give me the summary and the path.
