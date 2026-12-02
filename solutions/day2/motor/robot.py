"""Bench motor solution for Challenge 3: stop at the limit switch."""

import rev
import wpilib

ALLOW_REAL_OUTPUT = False  # Set True only after completing the hardware checklist.
MOTOR_CAN_ID = 20
SWITCH_DIO = 9
CONTROLLER_PORT = 0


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
        held = self.driver.getAButton()
        raw_switch = self.limit_switch.get()
        switch_pressed = not raw_switch
        request = 0.08 if held and not switch_pressed else 0.0
        connected = wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT)
        wpilib.SmartDashboard.putBoolean("A held", held)
        wpilib.SmartDashboard.putNumber("Requested output", request)
        if (
            ALLOW_REAL_OUTPUT
            and self.configured
            and connected
            and self.driver.getRightBumperButton()
        ):
            self.motor.set(request)
        else:
            self.motor.stopMotor()

    def disabledInit(self) -> None:
        self.motor.stopMotor()
        wpilib.SmartDashboard.putNumber("Requested output", 0.0)

    def autonomousInit(self) -> None:
        self.motor.stopMotor()

    def testInit(self) -> None:
        self.motor.stopMotor()
