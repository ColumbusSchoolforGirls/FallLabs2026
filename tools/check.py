"""Check every exercise in its own RobotPy project."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    for command in (
        ("black", "--check", "."),
        ("ruff", "check", "."),
        ("mypy",),
    ):
        subprocess.run([sys.executable, "-m", *command], cwd=ROOT, check=True)
    for directory in ("labs", "solutions"):
        for robot in sorted((ROOT / directory).glob("*/*/robot.py")):
            project = robot.parent
            print(f"Checking {project.relative_to(ROOT)}", flush=True)
            subprocess.run([sys.executable, "-m", "mypy", "."], cwd=project, check=True)
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "robotpy",
                    "test",
                    "--builtin",
                    "-j",
                    "1",
                    "--",
                    "-c",
                    "pyproject.toml",
                ],
                cwd=project,
                check=True,
            )
    subprocess.run([sys.executable, "-m", "pytest", "tests"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
