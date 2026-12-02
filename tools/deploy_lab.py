"""Check and deploy the robot project selected by the VS Code task."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    project = Path.cwd()
    if not project.is_relative_to(ROOT / "labs") or not (
        (project / "robot.py").is_file() and (project / "pyproject.toml").is_file()
    ):
        raise SystemExit("Run this task from a robot lab folder containing robot.py.")

    print(f"Checking and deploying {project.relative_to(ROOT)}", flush=True)
    for command in (("black", "--check", "."), ("ruff", "check", "."), ("mypy", ".")):
        result = subprocess.run([sys.executable, "-m", *command], check=False)
        if result.returncode:
            return result.returncode

    # The tank-drive lab uses the hardware-only checkout procedure.
    deploy_flag = (
        "--skip-tests" if project == ROOT / "labs/day3/tank-drive" else "--builtin"
    )
    return subprocess.run(
        [sys.executable, "-m", "robotpy", "deploy", deploy_flag], check=False
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
