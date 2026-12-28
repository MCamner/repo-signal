"""bin/repo-signal runs the checkout it belongs to, wherever it is started from."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

WRAPPER = Path(__file__).resolve().parents[1] / "bin" / "repo-signal"


def make_checkout(root: Path, name: str) -> Path:
    """A checkout holding the real wrapper and a CLI that only says its name."""
    checkout = root / name
    (checkout / "bin").mkdir(parents=True)
    shutil.copy2(WRAPPER, checkout / "bin" / "repo-signal")
    package = checkout / "repo_signal"
    package.mkdir()
    (package / "__init__.py").write_text("")
    (package / "cli.py").write_text(f"import sys\nprint({name!r}, *sys.argv[1:])\n")
    return checkout


class BinWrapperTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        # HOME holds a checkout of its own, which must not win.
        self.home_checkout = make_checkout(self.root / "home", "repo-signal")
        self.checkout = make_checkout(self.root, "work tree")

    def run_wrapper(self, wrapper: Path, cwd: Path) -> str:
        env = dict(os.environ, HOME=str(self.root / "home"))
        env.pop("PYTHONPATH", None)
        result = subprocess.run(
            [str(wrapper), "inspect", "a b"], cwd=cwd, env=env, text=True, capture_output=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def test_runs_its_own_checkout_not_the_one_in_home(self):
        out = self.run_wrapper(self.checkout / "bin" / "repo-signal", self.root)
        self.assertEqual(out, "work tree inspect a b")

    def test_another_checkout_as_current_directory_does_not_win(self):
        out = self.run_wrapper(self.checkout / "bin" / "repo-signal", self.home_checkout)
        self.assertEqual(out, "work tree inspect a b")

    def test_a_symlink_resolves_to_the_checkout_it_points_at(self):
        link = self.root / "link"
        link.symlink_to(self.checkout / "bin" / "repo-signal")
        self.assertEqual(self.run_wrapper(link, self.root), "work tree inspect a b")


if __name__ == "__main__":
    unittest.main()
