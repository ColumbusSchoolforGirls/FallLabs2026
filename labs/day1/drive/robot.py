"""Day 1 working drivetrain. Make edits near the top of this file."""

import math

import rev
import wpilib
from phoenix6.hardware import CANcoder
from wpimath import applyDeadband
from wpimath.geometry import Rotation2d, Translation2d
from wpimath.kinematics import ChassisSpeeds, SwerveDrive4Kinematics, SwerveModuleState

ALLOW_REAL_OUTPUT = False  # Set True only after completing the hardware checklist.


CONTROLLER_PORT = 0


DRIVE_SPEED: float = 0.40  # m/s. Try 0.20; keep at or below 0.40.


TURN_SPEED = 0.60  # rad/s


def chassis_request(forward: float, left: float, rotation: float) -> ChassisSpeeds:
    return ChassisSpeeds(
        forward * DRIVE_SPEED, left * DRIVE_SPEED, rotation * TURN_SPEED
    )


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
        request = chassis_request(
            forward * speed_scale, left * speed_scale, rotation * speed_scale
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


# Drivetrain hardware reference. Student edits for Day 1 are above.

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
        states = self.kinematics.toSwerveModuleStates(
            ChassisSpeeds.discretize(speeds, 0.02)
        )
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


DRIVE_METERS_PER_ROTATION = math.pi * 0.1016 / 8.14


TURN_RADIANS_PER_ROTATION = math.tau / (150 // 7)


MAX_DRIVE_OUTPUT = 0.25


MAX_TURN_OUTPUT = 0.20


class SwerveModule:
    def __init__(
        self, drive_id: int, turn_id: int, encoder_id: int, offset_degrees: float
    ) -> None:
        self.drive_motor = rev.SparkMax(
            drive_id, rev.SparkLowLevel.MotorType.kBrushless
        )
        self.turn_motor = rev.SparkMax(turn_id, rev.SparkLowLevel.MotorType.kBrushless)
        self.absolute_encoder = CANcoder(encoder_id)
        # Phoenix defaults to counterclockwise positive. Read the raw position
        # and use the branch's clockwise convention without writing CANcoder flash.
        from phoenix6.configs import CANcoderConfiguration
        from phoenix6.signals import SensorDirectionValue

        encoder_config = CANcoderConfiguration()  # type: ignore[no-untyped-call]
        encoder_status = self.absolute_encoder.configurator.refresh(encoder_config)
        # Inspect the configured direction so the same sign works on both a
        # factory-default encoder and one already configured by competition code.
        self.encoder_sign = (
            1.0
            if encoder_config.magnet_sensor.sensor_direction
            == SensorDirectionValue.CLOCKWISE_POSITIVE
            else -1.0
        )
        self.offset_degrees = offset_degrees

        drive = rev.SparkMaxConfig()
        drive.setIdleMode(rev.SparkBaseConfig.IdleMode.kBrake)
        drive.smartCurrentLimit(50)
        drive.encoder.positionConversionFactor(DRIVE_METERS_PER_ROTATION)
        drive.encoder.velocityConversionFactor(DRIVE_METERS_PER_ROTATION / 60)
        drive.closedLoop.setFeedbackSensor(rev.FeedbackSensor.kPrimaryEncoder)
        drive.closedLoop.feedForward.kS(0.1)
        drive.closedLoop.feedForward.kV(3.08)
        drive.closedLoop.outputRange(-MAX_DRIVE_OUTPUT, MAX_DRIVE_OUTPUT)
        turn = rev.SparkMaxConfig()
        turn.setIdleMode(rev.SparkBaseConfig.IdleMode.kBrake)
        turn.smartCurrentLimit(20)
        turn.encoder.positionConversionFactor(TURN_RADIANS_PER_ROTATION)
        turn.closedLoop.setFeedbackSensor(rev.FeedbackSensor.kPrimaryEncoder)
        turn.closedLoop.pid(0.5, 0, 0)
        turn.closedLoop.positionWrappingEnabled(True)
        turn.closedLoop.positionWrappingInputRange(0, math.tau)
        turn.closedLoop.outputRange(-MAX_TURN_OUTPUT, MAX_TURN_OUTPUT)
        drive_status = self.drive_motor.configure(
            drive,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kNoPersistParameters,
        )
        turn_status = self.turn_motor.configure(
            turn,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kNoPersistParameters,
        )
        self.configured = (
            encoder_status.is_ok()
            and abs(encoder_config.magnet_sensor.magnet_offset) < 1e-9
            and drive_status == rev.REVLibError.kOk
            and turn_status == rev.REVLibError.kOk
        )
        self.drive_controller = self.drive_motor.getClosedLoopController()
        self.turn_controller = self.turn_motor.getClosedLoopController()
        self.turn_encoder = self.turn_motor.getEncoder()

    def absolute_degrees(self) -> float:
        return (
            self.encoder_sign
            * self.absolute_encoder.get_absolute_position().value_as_double
            * 360
        )

    def encoder_healthy(self) -> bool:
        return self.absolute_encoder.get_absolute_position().status.is_ok()

    def synchronize(self) -> bool:
        if not self.configured or not self.encoder_healthy():
            return False
        angle = math.radians(self.absolute_degrees() - self.offset_degrees) % math.tau
        return self.turn_encoder.setPosition(angle) == rev.REVLibError.kOk

    def set_state(self, desired: SwerveModuleState) -> None:
        current = Rotation2d(self.turn_encoder.getPosition())
        desired.optimize(current)
        desired.cosineScale(current)
        self.drive_controller.setSetpoint(
            desired.speed, rev.SparkLowLevel.ControlType.kVelocity
        )
        self.turn_controller.setSetpoint(
            desired.angle.radians() % math.tau, rev.SparkLowLevel.ControlType.kPosition
        )

    def stop(self) -> None:
        self.drive_motor.stopMotor()
        self.turn_motor.stopMotor()
