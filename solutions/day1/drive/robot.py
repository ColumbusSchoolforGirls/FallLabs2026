"""Day 1 drive exercise. Edit the controls and speed scale here."""

import wpilib
from wpimath import applyDeadband
from wpimath.kinematics import ChassisSpeeds

from drivetrain import Drivetrain

ALLOW_REAL_OUTPUT = False  # Set True only after completing the hardware checklist.


CONTROLLER_PORT = 0


DRIVE_SPEED: float = 0.40  # m/s. Try 0.20; keep at or below 0.40.


TURN_SPEED = 0.60  # rad/s


class MyRobot(wpilib.TimedRobot):
    def robotInit(self) -> None:
        self.driver = wpilib.XboxController(CONTROLLER_PORT)
        self.drivetrain = Drivetrain()
        self.ready = False

    def robotPeriodic(self) -> None:
        self.drivetrain.report()
        wpilib.SmartDashboard.putBoolean("Swerve synchronized", self.ready)

    def teleopInit(self) -> None:
        self.ready = self.drivetrain.synchronize()

    def teleopPeriodic(self) -> None:
        # TODO after the first run: Try another axis or button mapping.
        forward = applyDeadband(-self.driver.getLeftY(), 0.10)
        left = applyDeadband(-self.driver.getLeftX(), 0.10)
        rotation = applyDeadband(-self.driver.getRightX(), 0.10)
        speed_scale: float = 1.0
        # TODO after the first run: Try changing the scale to 0.5.
        request = ChassisSpeeds(
            forward * speed_scale * DRIVE_SPEED,
            left * speed_scale * DRIVE_SPEED,
            rotation * speed_scale * TURN_SPEED,
        )
        wpilib.SmartDashboard.putNumber("Requested forward m/s", request.vx)
        wpilib.SmartDashboard.putNumber("Requested left m/s", request.vy)
        wpilib.SmartDashboard.putNumber("Requested rotation rad/s", request.omega)
        self.ready = self.ready and self.drivetrain.healthy()
        if (
            (ALLOW_REAL_OUTPUT or self.isSimulation())
            and self.ready
            and wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT)
            and self.driver.getRightBumperButton()
            and (request.vx != 0 or request.vy != 0 or request.omega != 0)
        ):
            self.drivetrain.drive(request)
        else:
            self.drivetrain.stop()

    def disabledInit(self) -> None:
        self.drivetrain.stop()

    def autonomousInit(self) -> None:
        self.drivetrain.stop()

    def testInit(self) -> None:
        self.drivetrain.stop()
