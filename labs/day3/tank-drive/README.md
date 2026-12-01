# Final driving challenge · Build tank drive from scratch

**Goal.** Identify and configure two motor controllers, then use two joystick
axes to control their outputs independently. Allow 30 minutes.

**Equipment.** A fixed-wheel training chassis with one brushless REV
SPARK MAX controller per side. Confirm that the motor and controller match this
project before physical testing. With power off, trace each side’s motor leads,
controller power, and CAN connections with the team. Record the details below.

| Side | Controller and motor model | CAN ID | Inverted? | Approved current limit (A) |
| --- | --- | --- | --- | --- |
| Left | | | | |
| Right | | | | |

Use the actual device IDs and approved settings from the worksheet. Confirm
the two CAN IDs are distinct. Start with the lab's 15% maximum output.

## Build and check

1. **TODO 1 — Identify devices.** Fill in the two hardware settings tuples in
   `robot.py` using the recorded CAN IDs, inversion, and approved current limits.
2. **TODOs 2–4 — Build and configure one controller.** Use the CAN ID to
   construct a brushless SparkMax. Apply inversion, current limit and brake
   mode. Display the configure result and only return a controller that
   configured successfully.
3. **TODO 5 — Hook up both controllers.** Call your configuration function
   once for each side. Keep `ALLOW_REAL_OUTPUT = False`, deploy while disabled,
   and check **Tank motor config ready** and both CAN configuration results.
4. **TODO 6 — Read the controller.** Read both stick Y axes, make forward
   positive, apply a deadband, and keep each output within the provided limit.
   With the chassis on blocks and real output still off, enable Teleop briefly
   to watch both dashboard requests while moving one stick at a time. Disable again.
5. **TODO 7 — Send outputs.** Send the left and right requests to their matching
   motor objects. Keep the supplied enable checks and stop calls. Follow the
   [deployment guide](../../../docs/deployment.md) before enabling real output. Once cleared, set `ALLOW_REAL_OUTPUT = True`,
   redeploy while disabled, and verify both sides on blocks before any floor test.

## Deploy from this lab folder

With the project Python environment active, run `python -m robotpy sync
--no-upgrade-project` while online. Run `python -m mypy .` after edits.
Connect to the robot network, confirm team 677, and deploy while disabled with
`python -m robotpy deploy --skip-tests`. This option bypasses RobotPy's
pre-deploy simulation tests, so use the disabled dashboard and on-blocks
checks above for each change before testing on the floor.

**Hints.** (1) Open the REV API signatures with editor autocomplete. Remember
that constructing a controller and creating its configuration are separate
steps. (2) Look up the no-persist option and check the return value from
`configure`. (3) Review how the Day 1 exercise reads a stick, corrects its
sign, and applies a deadband.

**Done when** either stick drives only its matching side, both sticks together
drive straight, opposite stick directions pivot, centered sticks request zero,
and releasing the right bumper or disabling stops both motors.

**Stretch.** On an approved clear floor, drive through a gate, pivot, and
return. Try a tighter turn by varying the two outputs independently.
