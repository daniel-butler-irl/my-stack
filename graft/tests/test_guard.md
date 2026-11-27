# tests/test_guard.py

- git · function · L11-L12 — def git(cwd: Path, *args: str) -> None
- make_repo · function · L15-L20 — def make_repo(root: Path, branch: str, release_exit: int = 0) -> None
- run_guard · function · L23-L27 — def run_guard(mode: str, event: object) -> subprocess.CompletedProcess
- PreTool · class · L30-L96 — class PreTool(unittest.TestCase)
- setUp · method · L31-L34 — def setUp(self)
- tearDown · method · L36-L37 — def tearDown(self)
- edit · method · L39-L40 — def edit(self, tool: str, path: str, key: str = "file_path") -> dict
- bash · method · L42-L43 — def bash(self, command: str) -> dict
- test_cases · method · L45-L87 — def test_cases(self)
- test_push_from_main_without_naming_it_is_blocked · method · L89-L96 — def test_push_from_main_without_naming_it_is_blocked(self)
- PostTool · class · L99-L122 — class PostTool(unittest.TestCase)
- test_cases · method · L100-L122 — def test_cases(self)
- Stop · class · L125-L148 — class Stop(unittest.TestCase)
- test_cases · method · L126-L137 — def test_cases(self)
- test_second_stop_attempt_is_allowed_so_the_hook_cannot_loop · method · L139-L144 — def test_second_stop_attempt_is_allowed_so_the_hook_cannot_loop(self)
- test_outside_a_git_repo_allows_stop · method · L146-L148 — def test_outside_a_git_repo_allows_stop(self)
