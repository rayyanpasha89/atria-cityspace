"""Check the Day 1–20 starter files without invoking the course grader.

From the repository root, run:
    python3.11 -m venv .venv
    . .venv/bin/activate
    python -m pip install pytest
    python scripts/preflight.py

Use `python -m pip install -r requirements.txt` in that environment if
you also need the fuller course stack. The graded starter Python files
can be syntax-checked without those dependencies. Keep credentials out
of the public repository. This script does not submit to Learnlytica.

Exit statuses: 0 local tests pass; 1+ syntax/test/tool failure; 5 no
local tests collected. A placeholder count is informational only.
"""
from __future__ import annotations

import ast
from pathlib import Path
import subprocess
import sys


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    placeholders = 0
    for day in range(1, 21):
        folder = root / f"day{day:02}"
        if not (folder / "TASK.md").is_file():
            print(f"{folder.name}: TASK.md missing", file=sys.stderr)
            return 1
        source = folder / "solution.py"
        try:
            code = source.read_text(encoding="utf-8")
            compile(code, str(source), "exec")
            tree = ast.parse(code, filename=str(source))
        except (OSError, SyntaxError) as exc:
            print(exc, file=sys.stderr)
            return 1
        count = sum(
            isinstance(node, ast.Raise)
            and isinstance(node.exc, ast.Name)
            and node.exc.id == "NotImplementedError"
            for node in ast.walk(tree)
        )
        placeholders += count
        print(f"{folder.name}: syntax OK; explicit placeholders: {count}")
    print(f"Checked 20 files; {placeholders} placeholders in total.", flush=True)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "tests", *[f"day{n:02}" for n in range(1, 21)]],
        cwd=root,
        check=False,
    )
    if result.returncode == 5:
        print("No local tests were collected; this is not a passing test run.")
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
