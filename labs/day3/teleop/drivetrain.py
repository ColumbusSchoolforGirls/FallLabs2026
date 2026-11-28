"""Convert a chassis request into four module states."""

import math

import wpilib
from wpimath.geometry import Translation2d
from wpimath.kinematics import ChassisSpeeds, SwerveDrive4Kinematics, SwerveModuleState

from swerve_module import SwerveModule

MAX_WHEEL_SPEED = 0.45  # meters per second
HALF_WIDTH = 0.2794  # BUBBLES, meters
MODULE_CONFIG = (
    (2, 3, 10, -151.875),
    (4, 5, 11, -81.125),
    (6, 7, 12, -136.04),
    (8, 9, 13, 39.20),
)


class Drivetrain:
    def __init__(self) -> None:
        self.modules = tuple(SwerveModule(*config) for config in MODULE_CONFIG)
        # WPILib coordinates: +X forward, +Y left. Check the corner labels on blocks.
        d = HALF_WIDTH
        self.kinematics = SwerveDrive4Kinematics(
            Translation2d(d, d),
            Translation2d(d, -d),
            Translation2d(-d, d),
            Translation2d(-d, -d),
        )

    def synchronize(self) -> bool:
        results = [module.synchronize() for module in self.modules]
        return all(results)

    def healthy(self) -> bool:
        return all(module.encoder_healthy() for module in self.modules)

    def drive(self, speeds: ChassisSpeeds) -> None:
        # TODO: Discretize the chassis speeds and convert to module states.
        states = self.kinematics.toSwerveModuleStates(ChassisSpeeds())
        limited = SwerveDrive4Kinematics.desaturateWheelSpeeds(states, MAX_WHEEL_SPEED)
        for module, state in zip(self.modules, limited, strict=True):
            module.set_state(SwerveModuleState(state.speed, state.angle))

    def stop(self) -> None:
        for module in self.modules:
            module.stop()

    def report(self) -> None:
        for label, module in zip(("FL", "FR", "BL", "BR"), self.modules, strict=True):
            wpilib.SmartDashboard.putNumber(
                f"{label} absolute deg", module.absolute_degrees()
            )
            wpilib.SmartDashboard.putNumber(
                f"{label} relative deg", math.degrees(module.turn_encoder.getPosition())
            )
            wpilib.SmartDashboard.putBoolean(
                f"{label} encoder healthy", module.encoder_healthy()
            )
