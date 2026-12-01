"""Two-motor tank drive using direct Spark MAX outputs."""

import rev
import wpilib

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
    # TODO 2: Construct the brushless SparkMax using can_id.
    # TODO 3: Create a SparkMaxConfig and set inversion, current limit, and idle mode.
    # TODO 4: Apply the config without persisting it. Publish the status and
    # return the controller only if configuration succeeds.
    return None


class MyRobot(wpilib.TimedRobot):
    def robotInit(self) -> None:
        self.driver = wpilib.XboxController(CONTROLLER_PORT)
        self.left_motor: rev.SparkMax | None = None
        self.right_motor: rev.SparkMax | None = None
        # TODO 1: Fill in LEFT_HARDWARE and RIGHT_HARDWARE above from the worksheet.
        left_settings = LEFT_HARDWARE
        right_settings = RIGHT_HARDWARE
        if (
            left_settings is not None
            and right_settings is not None
            and left_settings[0] != right_settings[0]
        ):
            # TODO 5: Configure each controller with its own settings and save it
            # in self.left_motor or self.right_motor.
            pass

    def robotPeriodic(self) -> None:
        wpilib.SmartDashboard.putBoolean(
            "Tank motor config ready",
            self.left_motor is not None and self.right_motor is not None,
        )

    def teleopPeriodic(self) -> None:
        # TODO 6: Read both Y axes, handle joystick drift, and scale each
        # output to the range from -MAX_OUTPUT through MAX_OUTPUT.
        left_request = 0.0
        right_request = 0.0
        wpilib.SmartDashboard.putNumber("Tank left request", left_request)
        wpilib.SmartDashboard.putNumber("Tank right request", right_request)
        if (
            ALLOW_REAL_OUTPUT
            and self.left_motor is not None
            and self.right_motor is not None
            and wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT)
            and self.driver.getRightBumperButton()
        ):
            # TODO 7: Send each request to its own motor using the REV API.
            self.stop_motors()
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
