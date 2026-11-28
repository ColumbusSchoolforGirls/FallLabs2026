"""Install team dependencies into the workspace .venv selected in VS Code."""

import subprocess
import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    if Path(sys.prefix).resolve() != (root / ".venv").resolve():
        raise SystemExit(
            "Select this workspace's .venv with Python: Select Interpreter. "
            "Create it with Python: Create Environment if needed. "
            "Dependencies were not installed."
        )
    if sys.version_info[:2] != (3, 14):
        raise SystemExit("Recreate .venv with Python 3.14 to match the 2026 roboRIO.")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "-r", "requirements-dev.txt"],
        cwd=root,
        check=True,
    )


if __name__ == "__main__":
    main()
