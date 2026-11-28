# Configure one motor

**Goal.** Connect a real REV controller object to its CAN ID and apply a typed configuration.

**Starter and expected behavior.** `robot.py` constructs the controller and reports its ID. Complete the TODOs so the configuration status appears in SmartDashboard. This exercise requests zero throughout.

1. Verify the controller and CAN ID with the [hardware map](../../../docs/hardware.md). Compare `mechanism_config()` and `Intake.__init__` in the team template.
2. Set inversion, current limit, idle behavior, and the existing ramp. Apply the configuration using the REV API without persisting to flash.
3. Check the vendor return status in simulation, then compare disabled physical diagnostics when approved.

**Hints.** (1) A SparkMax and a SparkMaxConfig are separate objects. (2) Use editor signature hints for `inverted`, `smartCurrentLimit`, and `setIdleMode`. (3) Compare the return from `configure` with the REV success enum and display its name.

**Done when** your settings match the verified hardware map, the status is visible, you can explain brake versus coast, and the motion request stays zero.

**Stretch.** Find the correct documentation for reading current and display it while disabled.
