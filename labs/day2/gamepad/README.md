# Retract with a gamepad

**Goal.** Turn a button Boolean into a bounded output on every teleop tick.

**Starter and expected behavior.** Edit the TODO in `robot.py`. A requests negative retract output, and releasing A requests zero. Real motion also requires right bumper, a connected controller and a clear retracted switch.

1. Watch `A held` in simulation and match the Driver Station USB slot to `CONTROLLER_PORT`.
2. Fill in the request from the held button. Keep the independent limit and output clamp.
3. In simulation, check the dashboard with A released and held. Use the [deployment guide](../../../docs/deployment.md) before a supervised physical run.

**Hints.** (1) Start with the released case. (2) The API call returns a Boolean. (3) The provided typed `requested_output` can use a clear-switch input for this exercise.

**Done when** the request is 0.0 released and −0.08 held, right-bumper release stops the motor command, and disable clears the request.

**Stretch.** Use a second button to request half speed and prove both release paths stop.
