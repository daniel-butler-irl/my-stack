# tests/test_guard.py

- git · function · L11-L12 — def git(cwd: Path, *args: str) -> None
- make_repo · function · L15-L20 — def make_repo(root: Path, branch: str, release_exit: int = 0) -> None
- run_guard · function · L23-L27 — def run_guard(mode: str, event: object) -> subprocess.CompletedProcess
- PreTool · class · L30-L99 — class PreTool(unittest.TestCase)
- setUp · method · L31-L34 — def setUp(self)
- tearDown · method · L36-L37 — def tearDown(self)
- edit · method · L39-L40 — def edit(self, tool: str, path: str, key: str = "file_path") -> dict
- bash · method · L42-L43 — def bash(self, command: str) -> dict
- test_cases · method · L45-L90 — def test_cases(self)
- test_push_from_main_without_naming_it_is_blocked · method · L92-L99 — def test_push_from_main_without_naming_it_is_blocked(self)
- PostTool · class · L102-L125 — class PostTool(unittest.TestCase)
- test_cases · method · L103-L125 — def test_cases(self)
- Stop · class · L128-L151 — class Stop(unittest.TestCase)
- test_cases · method · L129-L140 — def test_cases(self)
- test_second_stop_attempt_is_allowed_so_the_hook_cannot_loop · method · L142-L147 — def test_second_stop_attempt_is_allowed_so_the_hook_cannot_loop(self)
- test_outside_a_git_repo_allows_stop · method · L149-L151 — def test_outside_a_git_repo_allows_stop(self)
