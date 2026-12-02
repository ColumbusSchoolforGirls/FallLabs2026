"""Bench motor practice with a gamepad and limit switch."""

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
        # TODO 1: Configure inversion, current limit, idle mode and ramp.
        # Apply the config without persisting it and publish the vendor status.
        wpilib.SmartDashboard.putString("Motor configuration", "TODO")

    def robotPeriodic(self) -> None:
        wpilib.SmartDashboard.putBoolean("Raw limit switch", self.limit_switch.get())
        wpilib.SmartDashboard.putBoolean(
            "Controller connected",
            wpilib.DriverStation.isJoystickConnected(CONTROLLER_PORT),
        )
        wpilib.SmartDashboard.putNumber("Motor CAN ID", MOTOR_CAN_ID)

    # Challenge 1: spin the motor when the robot enables
    # Challenge 2: spin the motor when the A button is pressed
    # Challenge 3: spin while A is held until the limit switch is hit
    def teleopPeriodic(self) -> None:
        pass

    def disabledInit(self) -> None:
        self.motor.stopMotor()
        wpilib.SmartDashboard.putNumber("Requested output", 0.0)

    def autonomousInit(self) -> None:
        self.motor.stopMotor()

    def testInit(self) -> None:
        self.motor.stopMotor()
