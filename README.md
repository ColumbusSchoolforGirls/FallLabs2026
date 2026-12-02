# FRC Fall Labs 2026

Team 677’s three-day RobotPy lab. Start in [setup](docs/setup.md), then open the
README inside your exercise folder. Rotate programmer, operator, and observer
after each run so everyone edits, deploys, enables, tests, and disables.

| Day | Projects | What you’ll do |
| --- | --- | --- |
| 1 · Meet the robot | [Python warm-up](labs/day1/python-basics) · [Drive](labs/day1/drive) | Practice Python, find the hardware, then deploy and modify a working robot |
| 2 · Program hardware | [Bench motor lab](labs/day2/motor) | Configure a SparkMax, spin a bench motor, then control it with a button and a switch |
| 3 · Swerve | [Module](labs/day3/module) · [Teleop](labs/day3/teleop) · [Tank drive](labs/day3/tank-drive) | Bring up one module, check its calibration, then build a separate tank-drive project from bare motors |

Bring the [scavenger hunt](docs/scavenger-hunt.md) to the robot. Use the [hardware
map](docs/hardware.md), [debugging sheet](docs/debugging.md), and [deployment and
recovery guide](docs/deployment.md) during the labs. Instructors can use the
[facilitator plan](docs/facilitator.md) and [reference projects](solutions/README.md).

## Deploy to the robot

### VS Code tasks

1. Open the repository root in VS Code. Set up the shared .venv and run
   **Robot: Install/update dependencies** if needed.
2. While online, open **Tasks: Run Task → Lab: Sync robot dependencies** and
   pick the lab you plan to deploy.
3. Save your edits. Connect to the robot network and confirm Driver Station
   is disabled for team 677.
4. Run **Tasks: Run Task → Lab: Deploy to robot** and pick the same lab.
   The task checks that lab and deploys it from its own folder. For tank
   drive, it uses the lab’s hardware-only workflow and skips simulated
   lifecycle tests. Verify the deploy in the task terminal before enabling.

### Terminal equivalent

Set up and activate the repository’s Python 3.14 `.venv` in the VS Code
terminal. From the repository root, install the pinned dependencies and run
the same checks as the **Robot: Check code** task.

```sh
python -m pip install -r requirements-dev.txt
python tools/check.py
```

While online, change into the robot exercise you want to deploy and cache its
roboRIO packages. This example uses the Day 1 drive lab.

```sh
cd labs/day1/drive
python -m robotpy sync --no-upgrade-project
```

Connect the laptop to the robot network and leave the robot **disabled** in
Driver Station. Confirm the exercise folder and team number (**677**) in its
`.wpilib/wpilib_preferences.json`. Save your changes, then run these commands
from that same exercise folder.

```sh
python -m mypy .
python -m robotpy deploy --builtin
```

The `--builtin` flag runs RobotPy’s lifecycle tests before deployment. Check
the terminal for a successful deploy and confirm Driver Station sees robot code.
Follow the [physical test checklist](docs/deployment.md#physical-test-checklist)
before enabling. To switch labs, disable first and change into the new exercise
folder.
