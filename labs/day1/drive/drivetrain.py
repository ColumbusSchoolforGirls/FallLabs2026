"""Day 1 drivetrain hardware and individual swerve module control."""

import math

import rev
import wpilib
from phoenix6.hardware import CANcoder
from wpimath.geometry import Rotation2d, Translation2d
from wpimath.kinematics import ChassisSpeeds, SwerveDrive4Kinematics, SwerveModuleState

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
