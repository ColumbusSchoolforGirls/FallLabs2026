# Stop at the retracted switch

**Goal.** Write and test a typed decision using two Boolean inputs.

**Starter and expected behavior.** In `robot.py`, complete `requested_output` so the motor requests retract only while A is held and the active-low switch is clear. The application has a separate physical output limit check.

1. Record a truth table for A held/released and DIO true/false.
2. Fill in the TODO and run all four combinations in HALSim using USB 0 and DIO 9.
3. While disabled, compare physical switch readings when safe to do so. Follow the [deployment guide](../../../docs/deployment.md) for any motion test.

**Hints.** (1) Pressed reads false. (2) Only one row requests motion. (3) Use `and` to require both the button and clear switch.

**Done when** the dashboard matches all four rows and pressing the switch while holding A changes the request to zero on the next tick.

**Stretch.** Design a status indicator with distinct released, retracting, and at-limit states. Show your truth table before coding.
