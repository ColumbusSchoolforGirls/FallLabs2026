"""Bring up only BUBBLES's front-left module while the chassis is on blocks."""

import math

import wpilib
from wpimath.geometry import Rotation2d
from wpimath.kinematics import SwerveModuleState

from swerve_module import SwerveModule

ALLOW_REAL_OUTPUT = False
CONTROLLER_PORT = 0
OFFSET_DEGREES = -151.875


def requested_state(left: bool, forward: bool, roll: bool) -> SwerveModuleState:
    # TODO: Select the 90-degree heading when X is held.
    angle = 0.0
    # TODO: Request a small drive speed only when Y and a heading are held.
    speed = 0.0
    return SwerveModuleState(speed, Rotation2d.fromDegrees(angle))


class MyRobot(wpilib.TimedRobot):
    def robotInit(self) -> None:
        self.module = SwerveModule(2, 3, 10, OFFSET_DEGREES)
        self.driver = wpilib.XboxController(CONTROLLER_PORT)
        self.ready = False

    def robotPeriodic(self) -> None:
        wpilib.SmartDashboard.putNumber("Absolute deg", self.module.absolute_degrees())
        wpilib.SmartDashboard.putNumber(
            "Absolute minus offset deg",
            (self.module.absolute_degrees() - OFFSET_DEGREES) % 360,
        )
        wpilib.SmartDashboard.putNumber(
            "Relative deg", math.degrees(self.module.turn_encoder.getPosition())
        )
        wpilib.SmartDashboard.putBoolean(
            "Absolute healthy", self.module.encoder_healthy()
        )
        wpilib.SmartDashboard.putBoolean("Module synchronized", self.ready)

    def teleopInit(self) -> None:
        self.ready = self.module.synchronize()

    def teleopPeriodic(self) -> None:
        left = self.driver.getXButton()
        forward = self.driver.getAButton()
        self.ready = self.ready and self.module.encoder_healthy()
        if (
            (ALLOW_REAL_OUTPUT or self.isSimulation())
            and self.ready
            and wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT)
            and self.driver.getRightBumperButton()
            and (left or forward)
        ):
            self.module.set_state(
                requested_state(left, forward, self.driver.getYButton())
            )
        else:
            self.module.stop()

    def disabledInit(self) -> None:
        self.module.stop()

    def autonomousInit(self) -> None:
        self.module.stop()

    def testInit(self) -> None:
        self.module.stop()
