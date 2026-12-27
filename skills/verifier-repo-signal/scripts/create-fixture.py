#!/usr/bin/env python3
"""Create a tiny committed fixture repo under an existing empty directory."""
import argparse
import os
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    root = args.directory.resolve()
    if not root.is_dir() or any(root.iterdir()):
        parser.error("directory must exist and be empty")
    repo = root / "repo"
    repo.mkdir()
    (repo / "README.md").write_text("# Verify fixture\n\nA local Python greeting tool.\n\n## Usage\n\nRun python main.py.\n")
    (repo / "VERSION").write_text("0.1.0\n")
    (repo / "main.py").write_text('def greet(name):\n    return f"Hello, {name}"\n\nif __name__ == "__main__":\n    print(greet("fixture"))\n')
    (repo / ".gitignore").write_text("__pycache__/\n.repo-signal/\n")
    env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    git = ["git", "-c", "core.hooksPath=" + os.devnull, "-c", "commit.gpgsign=false",
           "-c", "user.name=Verify fixture", "-c", "user.email=fixture@example.invalid"]
    for args in (["-c", "init.templateDir=", "init", "-b", "main"], ["add", "."], ["commit", "-m", "Fixture"]):
        subprocess.run(git + args, cwd=repo, env=env, check=True, capture_output=True, text=True)
    print(repo)


if __name__ == "__main__":
    main()
