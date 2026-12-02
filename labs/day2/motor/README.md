# Day 2 · Spin a bench motor

Use the same [robot.py](robot.py) throughout. Configure the controller once,
then change what triggers the motor in each challenge. Use a secured,
unloaded bench motor. Confirm its controller type, CAN ID, inversion, and
approved current setting before applying the configuration. The starter uses
a brushless Spark MAX on CAN 20, a gamepad on USB 0, and an active-low switch
on DIO 9. Verify those assignments against your setup.

## Configure the Spark MAX (30 minutes)

Complete TODO 1 in `robotInit`. Set inversion, current limit, brake mode, and
ramp using the approved settings. Apply the configuration without persisting
to flash, display the returned status, and save whether configuration succeeded
in `self.configured`.

Keep `ALLOW_REAL_OUTPUT = False` and check **Motor configuration** while the
robot is disabled. Find the method signatures for `SparkMaxConfig` and
`configure` in your editor if you get stuck.

## Challenge 1 · Spin in teleop

Replace `pass` in `teleopPeriodic` with a steady request for 0.08 output (8%),
or the lower value approved for your setup. Publish **Requested output**.
Send the request only when real output is allowed, configuration succeeded,
the controller is connected, and the right bumper is held. Otherwise stop
the motor. Keep the starter's mode-change stops.

Check the dashboard with output locked off. After the
[physical test checklist](../../../docs/deployment.md#physical-test-checklist)
and bench approval, enable output for a brief test. Release the right bumper
and disable to verify that both actions stop the motor.

## Challenge 2 · Spin while A is held (30 minutes)

Keep the motor gate and dashboard from Challenge 1. Change the request so
holding A requests 0.08 and releasing A requests zero. Publish **A held** to
compare the raw input with your request. Verify all of these cases:

| Input | Expected result |
| --- | --- |
| A released | Request is zero |
| A and right bumper held | Motor can spin with output permitted |
| A still held, right bumper released | Motor stops |

## Challenge 3 · Hold A until the limit switch is hit (25 minutes)

Keep the A-button logic and read DIO 9 each tick. The switch is active-low,
so **Raw limit switch** shows false when pressed. Request 0.08 only while A is
held and the switch is clear. Keep the same right-bumper and output gate.

With real output off, test these cases:

| A button | Limit switch | Expected request |
| --- | --- | --- |
| Released | Clear | 0.00 |
| Released | Pressed | 0.00 |
| Held | Clear | 0.08 |
| Held | Pressed | 0.00 |

While holding A, press the switch and confirm **Requested output** drops to
zero on the next teleop tick. If the switch clears while A is still held, the
request resumes. Release A before clearing the switch during a physical test.

## Debug a fault (25 minutes)

Save a checkpoint, then keep real output off while a partner changes one
thing in a scratch copy. Try reversing the switch condition, changing the
controller port, changing the request scale, or introducing a type error.
Compare the raw input with **Requested output**, fix the first mismatch,
and repeat the same check to verify the repair.

## Experiment and recap (15 minutes)

Add a half-speed input or a dashboard indicator that shows when the switch
is pressed. Predict what should happen, then show a partner how you checked it.
