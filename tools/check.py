"""Check every exercise in its own RobotPy project."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    for command in (
        ("black", "--check", "."),
        ("ruff", "check", "."),
        ("mypy",),
    ):
        subprocess.run([sys.executable, "-m", *command], cwd=ROOT, check=True)
    for directory in ("labs", "solutions"):
        notebook_path = ROOT / directory / "day1/python-basics/drive_practice.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        code = "\n\n".join(
            "".join(cell["source"])
            for cell in notebook["cells"]
            if cell["cell_type"] == "code"
        )
        with TemporaryDirectory() as temporary_directory:
            practice_script = Path(temporary_directory) / "drive_practice.py"
            practice_script.write_text(code, encoding="utf-8")
            subprocess.run(
                [sys.executable, "-m", "mypy", str(practice_script)],
                cwd=ROOT,
                check=True,
            )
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
