# Deploy, test, and recover

Each exercise directory is a complete RobotPy project. From that directory,
with the root `.venv` active, run `python -m mypy .` and
`python -m robotpy test --builtin -j 1`. To switch projects, disable first and
change to the new directory before deploying. Check the terminal path and the
team number (677) before using `python -m robotpy deploy --builtin`.

## Physical test checklist

- Confirm the actual robot and devices using the [hardware map](hardware.md).
  With the robot disabled, compare controller IDs, firmware, USB slot, switch
  readings, calibration and module position. Have the supervising adult verify
  the selected profile, limits, expected direction and clearances before motion.
- Secure the chassis on stable blocks for initial swerve tests. Keep everyone
  clear of wheels and mechanism travel. For intake, verify mechanical clearance,
  expected retract direction and switch actuation before enabling.
- Leave `ALLOW_REAL_OUTPUT = False` for the first deployment and use disabled
  dashboards. After approval, change it in your lab’s `robot.py`, save and
  redeploy with Driver Station disabled. Use short commands and have an operator
  ready to disable. Release the right bumper to remove motor commands.
- For floor tests, use a clear controlled area after the on-blocks direction and
  stop checks. Disable if an encoder disagrees, a device faults, the motor moves
  unexpectedly, or the stop behavior fails. Diagnose in simulation or while disabled.
- Configuration and fault exercises use disabled diagnostics or simulation.
  Revert the real-output switch after physical work and redeploy with it off.

## Recover

1. Release the controls and disable in Driver Station. If motion continues, use
   the emergency stop and follow the team’s established reset procedure.
2. Save your edits in Git or copy the exercise folder outside the deployment
   directory. Compare with the matching folder under `solutions/` or run that
   folder directly as its own project. Confirm its real-output switch is off.
3. Recheck the robot identity, run validation, then deploy from the recovery folder.
   Verify output on the dashboard before returning to physical testing.
4. At teardown, with the robot disabled, restore the team’s approved robot image
   or application using the team’s deployment procedure. Verify its startup and
   expected disabled behavior. Record which project is left on the roboRIO.

“Recovery” here means a code baseline exercised by automated checks. Physical
commissioning of that baseline is part of the lab setup.
