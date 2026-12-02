# Day 2 · Build up intake control

Complete the TODOs in [robot.py](robot.py) in order. Keep editing the same
file throughout the lab. The starter reports hardware and controller readings
and requests zero motor output.

## 1. Configure the motor (30 minutes)

**Goal.** Apply the intake deploy motor settings and confirm the controller
accepted them.

1. Match the controller to its CAN ID in the [hardware map](../../../docs/hardware.md).
2. At TODO 1, set the confirmed inversion, current limit, idle behavior and
   ramp. Apply the configuration without persisting it to flash. Report the
   vendor status and update the configuration flag.
3. Check the configuration diagnostics while disabled.

**Hints.** A `SparkMax` is the device and a `SparkMaxConfig` holds the settings.
Start with the signatures for `inverted`, `smartCurrentLimit`, and `setIdleMode`.
The return value from `configure` tells you whether to set the flag.

**Done when** configuration status is visible, you can explain brake versus
coast, and the request stays at zero.

## 2. Request retraction with a gamepad (30 minutes)

**Goal.** Use the A button to make a bounded request on each teleop tick.

At TODO 2, implement `gamepad_output`. In Teleop, watch **A held** and
**Requested output** while you press and release A. Keep real output off until
the [physical test checklist](../../../docs/deployment.md#physical-test-checklist)
has been completed. The independent motor gate already checks the switch,
right bumper, and controller connection.

**Hints.** Start with the released case. The button value is a Boolean, and
the supplied maximum retract output is a magnitude.

**Done when** holding A requests −0.08, releasing A requests zero, and
releasing the right bumper or disabling stops motor commands.

## 3. Stop at the retracted switch (25 minutes)

**Goal.** Use a sensor reading to stop the request itself.

At TODO 3, extend `requested_output` so it calls your gamepad function when
the switch is clear and returns zero when the switch is pressed. Predict and
check all four combinations using HALSim DIO 9 or a supervised check with
real output off. Keep the independent motor gate.

**Hints.** An active-low switch reads false when pressed. Only one
combination should produce a nonzero request.

**Done when** the request drops to zero when the switch is pressed, even
with A still held, and the other three cases match your truth table.

## 4. Debug one fault (25 minutes)

**Goal.** Trace the first incorrect signal and show that your fix holds.

After TODO 3 works, save a clean checkpoint. In a scratch copy of your
project, have a partner introduce one fault without telling you which.
Use simulation or disabled diagnostics and leave real output off. Find and
repair the fault, rerun your original check, then switch roles.

| Symptom | Fault to introduce |
| --- | --- |
| The switch stops the request at the wrong time | Reverse the switch condition |
| Controller input never changes | Change the controller port |
| The device ID differs from the hardware map | Change the CAN ID in a simulation copy |
| The direction or magnitude differs from the plan | Flip inversion or change the request scale |
| A static check fails | Pass a string where a number is expected |
| The dashboard request stays on after release | Publish the request only while A is held |

**Hints.** Start with the raw button and switch values. Compare the first
unexpected value with your truth table. For a type error, find the file and
line in the diagnostic and look at the API signature.

**Done when** you can name the first incorrect value and a partner can repeat
your verification.

## Experiment and recap (15 minutes)

Add a half-speed button or a status indicator for idle, retracting, and at
the limit. Write down the expected behavior first and show a teammate how
you checked it.
