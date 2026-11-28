# Debugging at the robot

Write down the expected behavior, actual behavior, and first mismatching
dashboard reading. Disable first if motion is unexpected. Check one layer at a
time and change one thing per run.

| Clue | First check |
| --- | --- |
| Driver Station has no robot code | Confirm deployment succeeded, then read robot console and connection status |
| Controller missing or input doesn’t change | Inspect Driver Station USB order and button indicators |
| Configure fails or CAN ID missing | Compare the device label and vendor diagnostic listing with code, then check power and CAN |
| Output request looks right but direction is wrong | Disable. Compare configured inversion and the actual mechanism’s positive direction |
| Switch always or never stops | Compare DIO raw pressed and released. An active-low switch reports false when pressed |
| Speed is much too high or low | Compare raw input, scale, units, and requested output |
| A Python traceback appears | Read the last line first, then locate the first stack frame in your file |
| Output persists after release | Check that every branch sends zero or calls stop. Reproduce in simulation |
| One swerve corner points wrong | Check physical corner label, encoder status, forward offset and relative angle after sync |

Use your editor’s **Go to Definition** and signature hints on calls such as
`config.smartCurrentLimit`. Look up the same method in the installed vendor
API or RobotPy help. Record the file, line, observed value, and next test when
asking a teammate for help.
