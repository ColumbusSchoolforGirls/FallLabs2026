"""Two-motor tank drive using direct Spark MAX outputs."""

import rev
import wpilib
from wpimath import applyDeadband

ALLOW_REAL_OUTPUT = False
CONTROLLER_PORT = 0
MAX_OUTPUT = 0.15

# Each entry is (CAN ID, inverted, current limit in amps).
# Fill these from the hardware worksheet before a physical test.
LEFT_HARDWARE: tuple[int, bool, int] | None = None
RIGHT_HARDWARE: tuple[int, bool, int] | None = None


def configure_motor(
    can_id: int, inverted: bool, current_limit: int
) -> rev.SparkMax | None:
    motor = rev.SparkMax(can_id, rev.SparkLowLevel.MotorType.kBrushless)
    config = rev.SparkMaxConfig()
    config.inverted(inverted)
    config.smartCurrentLimit(current_limit)
    config.setIdleMode(rev.SparkBaseConfig.IdleMode.kBrake)
    status = motor.configure(
        config, rev.ResetMode.kResetSafeParameters, rev.PersistMode.kNoPersistParameters
    )
    wpilib.SmartDashboard.putString(f"Tank CAN {can_id} configuration", status.name)
    if status != rev.REVLibError.kOk:
        return None
    return motor


class MyRobot(wpilib.TimedRobot):
    def robotInit(self) -> None:
        self.driver = wpilib.XboxController(CONTROLLER_PORT)
        self.left_motor: rev.SparkMax | None = None
        self.right_motor: rev.SparkMax | None = None
        left_settings = LEFT_HARDWARE
        right_settings = RIGHT_HARDWARE
        if (
            left_settings is not None
            and right_settings is not None
            and left_settings[0] != right_settings[0]
        ):
            self.left_motor = configure_motor(*left_settings)
            self.right_motor = configure_motor(*right_settings)

    def robotPeriodic(self) -> None:
        wpilib.SmartDashboard.putBoolean(
            "Tank motor config ready",
            self.left_motor is not None and self.right_motor is not None,
        )

    def teleopPeriodic(self) -> None:
        left_request = applyDeadband(-self.driver.getLeftY(), 0.10) * MAX_OUTPUT
        right_request = applyDeadband(-self.driver.getRightY(), 0.10) * MAX_OUTPUT
        wpilib.SmartDashboard.putNumber("Tank left request", left_request)
        wpilib.SmartDashboard.putNumber("Tank right request", right_request)
        if (
            ALLOW_REAL_OUTPUT
            and self.left_motor is not None
            and self.right_motor is not None
            and wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT)
            and self.driver.getRightBumperButton()
        ):
            self.left_motor.set(left_request)
            self.right_motor.set(right_request)
        else:
            self.stop_motors()

    def stop_motors(self) -> None:
        if self.left_motor is not None:
            self.left_motor.stopMotor()
        if self.right_motor is not None:
            self.right_motor.stopMotor()

    def disabledInit(self) -> None:
        self.stop_motors()
        wpilib.SmartDashboard.putNumber("Tank left request", 0.0)
        wpilib.SmartDashboard.putNumber("Tank right request", 0.0)

    def autonomousInit(self) -> None:
        self.stop_motors()

    def testInit(self) -> None:
        self.stop_motors()
