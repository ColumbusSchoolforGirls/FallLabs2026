# Drive and remix

**Goal.** Deploy an existing robot and use variables, arithmetic, and function calls to change how it drives.

**Starter and expected behavior.** In `robot.py`, holding right bumper allows the left stick to translate and right stick X to rotate. A centered stick or released bumper removes all module commands. The dashboard shows requests and encoder readings.

Make your edits in [robot.py](robot.py). The motor and encoder setup lives in [drivetrain.py](drivetrain.py).

1. Before editing, predict the forward request for full stick and then for half stick. Run the baseline in simulation and compare dashboard values.
2. Follow the [deployment guide](../../../docs/deployment.md). When the robot is cleared for motion, test the baseline on blocks.
3. At the TODO, change the scale from 1.0 to 0.5. Change one input mapping, such as rotation from right X to left X for a simulation-only experiment. Predict which inputs will now affect both commands. Restore independent mappings before the physical test.
4. Every student performs an edit, deploy, enable, test, and disable. Record the before/after request and stop check.

**Hints.** (1) Search for `speed_scale` and `getRightX`. (2) Follow the three arguments to `ChassisSpeeds`. (3) Multiplication changes magnitude and a leading minus changes sign.

**Done when** full forward stick requests 0.20 m/s at half scale, the mapping experiment matches your prediction, and the drive stops after release and disable.

**Stretch.** Build a slow slalom on an approved clear floor and compare two speed scales using the same checkpoints.
