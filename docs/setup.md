# Set up your laptop

1. Install 64-bit Python **3.14** and VS Code. Open the repository root in VS Code and install its recommended extensions.
2. Run **Python: Create Environment → Venv**, select Python 3.14, and create `.venv` at the repository root. Select that interpreter with **Python: Select Interpreter**.
3. Run **Robot: Install/update dependencies**. If using a terminal, activate the root environment and run `python -m pip install -r requirements-dev.txt`.
4. Run **Robot: Check code** or `python tools/check.py` from the repository root. To type-check one project while editing, open a terminal in its folder with the same environment and run `python -m mypy .`. Look in VS Code’s Problems panel for live diagnostics.
5. With the environment active, change into the exercise directory. Run `python -m robotpy sync --no-upgrade-project` there while online to prepare the roboRIO packages. Run `python -m robotpy sim` to open HALSim. You can also open the exercise’s `robot.py` and use the simulator launch configuration.

In HALSim, select a joystick or keyboard joystick and assign it to slot 0. Use
the Driver Station panel to enable Teleop or disable the robot. Use the DIO
panel on Day 2 to change channel 9. Open the SmartDashboard/NetworkTables values
for the signals listed in each lesson. Swerve simulation checks code and
requested states; it has no drivetrain physics or measured module motion.

The VS Code task list matches the team template. Its root-level simulation,
deployment, and lifecycle tasks assume a single robot project. In Fall Labs,
use the commands above and the [deployment guide](deployment.md) from the
selected exercise folder. Vision capture and replay tasks belong to the
template project.
