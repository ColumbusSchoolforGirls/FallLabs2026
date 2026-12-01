# Hardware scavenger hunt

Work around the disabled robot with a partner. For each item, find the label and
write its manufacturer/model, location, job and one connection.

| Find | Label and location | Job and connection |
| --- | --- | --- |
| roboRIO | | |
| Radio | | |
| Battery, breaker, and power distribution | | |
| Drive and steering controllers | | |
| Drive and steering motors | | |
| Absolute encoder and relative encoder | | |
| Gyro | | |
| Intake motor and limit switch | | |

1. Draw the **signal path** from the joystick to the Driver Station, through the
   radio and roboRIO, then over CAN to a motor controller and out to a motor.
   Add the encoder’s return path.
2. Draw the **power path** from the battery to the motor. Where would a tripped
   breaker interrupt it? Which components could still communicate?
3. Pick one module. Find its three IDs in `MODULE_CONFIG` in the Day 1
   [drivetrain.py](../labs/day1/drive/drivetrain.py) and compare them to the hardware map. Point to the three matching devices.
4. Read the Driver Station tabs. Where do you find USB order, robot connection,
   battery voltage and faults? Point out Disable and emergency stop.
5. Pick a failure: joystick unplugged, radio offline, or one CAN controller
   missing. Predict the first clue you’d expect and the next check you’d make.
