# Drive four modules together

**Goal.** Turn joystick inputs into chassis speeds, then ask WPILib for four coordinated wheel states.

**Starter and expected behavior.** Complete the TODO in `robot.py` and the TODO in `drivetrain.py`. Forward should point all wheels along the chassis, strafe should point all four left, and pure rotation should produce tangential wheels. An equivalent flipped wheel angle and speed is valid.

1. Draw the required wheel vectors for forward, left, and counterclockwise rotation. Label the corners in FL, FR, BL, BR order.
2. Scale the inputs into meters per second and radians per second. Pass the resulting `ChassisSpeeds` through the 20 ms discretization and kinematics. Keep desaturation and all stop gates.
3. In HALSim, compare requested speeds and inspect the states in the debugger. Verify the sequence on blocks following the [deployment guide](../../../docs/deployment.md).
4. Once approved for the floor, take turns driving a square and estimating which joystick input made the biggest difference at each corner.

**Hints.** (1) Positive X means forward, positive Y left, and positive omega counterclockwise. (2) Construct one `ChassisSpeeds` from three scaled values. (3) Find `toSwerveModuleStates` on the existing `kinematics` object and pass it the result of `ChassisSpeeds.discretize`.

**Done when** pure translation produces parallel states, pure rotation produces tangential states, all states stay within the wheel limit, and centered controls, bumper release, and disable stop commands.

**Stretch.** Hold a spare button to halve all three requests for a precision course. For field-relative driving, first verify the navX heading sign and zero with the robot disabled, then explore `ChassisSpeeds.fromFieldRelativeSpeeds` in simulation.
