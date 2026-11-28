"""Intake deploy motor practice using the existing retracted limit switch."""

import rev
import wpilib

ALLOW_REAL_OUTPUT = False  # Set True only after completing the hardware checklist.
MOTOR_CAN_ID = 20
SWITCH_DIO = 9
CONTROLLER_PORT = 0
MAX_RETRACT_OUTPUT = 0.08


def requested_output(held: bool, raw_switch: bool) -> float:
    # DigitalInput returns False when the reference robot's switch is pressed.
    if held and raw_switch:
        return -MAX_RETRACT_OUTPUT
    return 0.0


class MyRobot(wpilib.TimedRobot):
    def robotInit(self) -> None:
        self.driver = wpilib.XboxController(CONTROLLER_PORT)
        self.limit_switch = wpilib.DigitalInput(SWITCH_DIO)
        self.motor = rev.SparkMax(MOTOR_CAN_ID, rev.SparkLowLevel.MotorType.kBrushless)
        config = rev.SparkMaxConfig()
        config.inverted(False)
        config.smartCurrentLimit(20)
        config.setIdleMode(rev.SparkBaseConfig.IdleMode.kBrake)
        config.openLoopRampRate(0.5)
        status = self.motor.configure(
            config,
            rev.ResetMode.kResetSafeParameters,
            rev.PersistMode.kNoPersistParameters,
        )
        self.configured = status == rev.REVLibError.kOk
        wpilib.SmartDashboard.putString("Motor configuration", status.name)

    def robotPeriodic(self) -> None:
        wpilib.SmartDashboard.putBoolean("Raw limit switch", self.limit_switch.get())
        wpilib.SmartDashboard.putBoolean(
            "Controller connected",
            wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT),
        )
        wpilib.SmartDashboard.putNumber("Motor CAN ID", MOTOR_CAN_ID)

    def teleopPeriodic(self) -> None:
        raw_switch = self.limit_switch.get()
        held = self.driver.getAButton()  # A requests retract
        # TODO: Translate the A button to a retract request or zero.
        output = 0.0
        wpilib.SmartDashboard.putBoolean("A held", held)
        wpilib.SmartDashboard.putNumber("Requested output", output)
        # Keep a separate physical limit check even while experimenting with logic.
        if (
            (ALLOW_REAL_OUTPUT or self.isSimulation())
            and self.configured
            and raw_switch
            and held
            and self.driver.getRightBumperButton()
            and wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT)
        ):
            self.motor.set(max(-MAX_RETRACT_OUTPUT, min(0.0, output)))
        else:
            self.motor.stopMotor()

    def disabledInit(self) -> None:
        self.motor.stopMotor()
        wpilib.SmartDashboard.putNumber("Requested output", 0.0)

    def autonomousInit(self) -> None:
        self.motor.stopMotor()

    def testInit(self) -> None:
        self.motor.stopMotor()
