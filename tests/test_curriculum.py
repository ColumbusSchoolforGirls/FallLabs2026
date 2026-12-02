"""Behavior examples for completed labs using the real WPILib math types."""

import math
import runpy
from pathlib import Path
from unittest.mock import Mock

import pytest
from wpimath.geometry import Translation2d
from wpimath.kinematics import ChassisSpeeds, SwerveDrive4Kinematics

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "held,raw_switch,expected",
    [(False, False, 0.0), (False, True, 0.0), (True, False, 0.0), (True, True, 0.08)],
)
@pytest.mark.parametrize("allow_output", [False, True])
def test_bench_motor_switch(
    monkeypatch: pytest.MonkeyPatch,
    held: bool,
    raw_switch: bool,
    expected: float,
    allow_output: bool,
) -> None:
    namespace = runpy.run_path(str(ROOT / "solutions/day2/motor/robot.py"))
    teleop = namespace["MyRobot"].teleopPeriodic
    monkeypatch.setitem(teleop.__globals__, "ALLOW_REAL_OUTPUT", allow_output)
    hardware = Mock()
    hardware.DriverStation.isJoystickConnected.return_value = True
    monkeypatch.setitem(teleop.__globals__, "wpilib", hardware)
    robot = Mock(configured=True)
    robot.limit_switch.get.return_value = raw_switch
    robot.driver.getAButton.return_value = held
    robot.driver.getRightBumperButton.return_value = True

    teleop(robot)

    hardware.SmartDashboard.putNumber.assert_called_once_with(
        "Requested output", expected
    )
    if allow_output:
        robot.motor.set.assert_called_once_with(expected)
    else:
        robot.motor.stopMotor.assert_called_once_with()
        robot.motor.set.assert_not_called()


def test_module_request(monkeypatch: pytest.MonkeyPatch) -> None:
    path = ROOT / "solutions/day3/module"
    monkeypatch.syspath_prepend(str(path))
    requested_state = runpy.run_path(str(path / "robot.py"))["requested_state"]
    assert requested_state(False, True, False).speed == 0.0
    assert requested_state(True, False, True).speed == 0.15
    assert requested_state(True, False, False).angle.degrees() == pytest.approx(90)


def test_translation_and_rotation() -> None:
    d = runpy.run_path(str(ROOT / "solutions/day1/drive/drivetrain.py"))["HALF_WIDTH"]
    request = ChassisSpeeds(0.40, 0.0, 0.0)
    kinematics = SwerveDrive4Kinematics(
        Translation2d(d, d),
        Translation2d(d, -d),
        Translation2d(-d, d),
        Translation2d(-d, -d),
    )
    assert [
        state.angle.degrees() for state in kinematics.toSwerveModuleStates(request)
    ] == [0.0] * 4
    spin = kinematics.toSwerveModuleStates(ChassisSpeeds(0, 0, 1))
    assert [state.angle.degrees() for state in spin] == pytest.approx(
        [135, 45, -135, -45]
    )
    assert spin[0].speed == pytest.approx(math.hypot(d, d))
