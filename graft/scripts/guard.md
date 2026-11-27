# scripts/guard.py

- git · function · L23-L25 — def git(cwd: Path, *args: str) -> str | None
- repo_root · function · L28-L30 — def repo_root(cwd: Path) -> Path | None
- under_vendor · function · L33-L36 — def under_vendor(path: str, cwd: Path) -> bool
- without_heredocs · function · L39-L50 — def without_heredocs(command: str) -> str
- git_commands · function · L53-L69 — def git_commands(command: str) -> list[list[str]]
- without_global_options · function · L72-L75 — def without_global_options(args: list[str]) -> list[str]
- skips_commit_hooks · function · L78-L87 — def skips_commit_hooks(args: list[str]) -> bool
- pushes_to_main · function · L90-L96 — def pushes_to_main(args: list[str], cwd: Path) -> bool
- bash_block_reason · function · L99-L106 — def bash_block_reason(command: str, cwd: Path) -> str | None
- pre_tool · function · L109-L119 — def pre_tool(event: dict) -> str | None
- post_tool · function · L122-L138 — def post_tool(event: dict) -> str | None
- stop · function · L141-L153 — def stop(event: dict) -> str | None
- main · function · L156-L171 — def main() -> int
