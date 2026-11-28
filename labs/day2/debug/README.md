# Debug a broken robot

**Goal.** Find the first incorrect signal, repair one fault, and prove it stays fixed.

**Starter and expected behavior.** `robot.py` has an intentional logic fault. The healthy behavior is a retract request only when A is held and the switch is clear. Use only simulation or disabled readings for this lab.

1. Write down your prediction. Test all four combinations, writing down raw switch, A state, and requested output.
2. Repair the first mismatch. Retest all four combinations.
3. Swap one fault from the list below with a partner in a scratch copy of this simulation project. Revert each fault before trying another.

| Symptom card | Fault to plant |
| --- | --- |
| Controller input never changes | Move the simulated joystick to a different slot |
| Device is missing from the expected location | Change CAN 20 to another ID in a scratch simulation copy and compare the dashboard ID with the map. Simulated CAN may still report success |
| Direction differs from the plan | Flip the inversion setting and inspect the configuration or simulated output sign |
| Switch stops at the wrong time | Reverse the Boolean test against the raw DIO |
| Request is the wrong magnitude | Change the request scale without changing the hard clamp |
| Static check or startup fails | Pass a string where an API expects a number and run mypy |
| Output request stays on after release | Update the dashboard request only in the held branch and observe the stale reading. Trace how omitting the separate motor stop would also leave a latched command |

**Hints.** (1) Start with the raw dashboard values. (2) Compare the first incorrect value with the truth table from Sensor. (3) Inspect the polarity in the function before touching any CAN settings.

**Done when** your written diagnosis names the first incorrect signal and a second student can repeat your successful verification.

**Stretch.** Write a new fault card with a symptom and evidence to collect. Keep the simulation-only motion gate.
