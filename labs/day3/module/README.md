# Bring up one swerve module

**Goal.** Separate wheel speed from steering angle and synchronize the relative encoder to a measured forward zero.

**Starter and expected behavior.** `robot.py` handles controls and `swerve_module.py` owns two SparkMax controllers and the CANcoder. After the TODOs, A requests 0°, X requests 90°, and adding Y asks for 0.15 m/s. Releasing right bumper stops both commands. Optimization may choose an equivalent wheel heading with reversed drive speed.

1. Sketch the drive and steering axes. Locate the front-left hardware from the map.
2. Implement the angle and speed decisions in `requested_state`. In simulation inspect or breakpoint the returned state for A, X, and X+Y.
3. On the disabled robot on blocks, align the wheel’s forward witness mark by hand when it is safe to do so. Record the absolute angle as the candidate zero. Compare it with the configured offset modulo 360°. Apply only a confirmed measurement, then re-enable in Teleop to synchronize and observe the relative reading.
4. Use a scratch simulation copy and shift the offset by 90°. Predict the diagnostic difference, compare reported angles, and restore the offset before any motion. If the physical values disagree, check encoder sign, corner ID, and whether a magnet offset is configured.

**Hints.** (1) An angle can change while speed is zero. (2) `Rotation2d.fromDegrees` handles the unit conversion. (3) Forward-referenced angle is absolute angle minus the recorded offset, wrapped around a full rotation.

**Done when** you can explain which sensor survives a reboot, the three state requests match your sketch, and you can find a wrong offset using the diagnostics.

**Stretch.** Add a 45° target and predict when optimization reverses the wheel speed.
