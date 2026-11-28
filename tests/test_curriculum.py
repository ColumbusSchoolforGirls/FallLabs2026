"""Behavior examples for completed labs using the real WPILib math types."""

import math
import runpy
from pathlib import Path
from typing import cast

import pytest
from wpimath.geometry import Translation2d
from wpimath.kinematics import ChassisSpeeds, SwerveDrive4Kinematics

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "held,clear,expected",
    [(False, False, 0.0), (False, True, 0.0), (True, False, 0.0), (True, True, -0.08)],
)
def test_sensor_truth_table(held: bool, clear: bool, expected: float) -> None:
    functions = runpy.run_path(str(ROOT / "solutions/day2/sensor/robot.py"))
    assert functions["requested_output"](held, clear) == expected


def test_module_request(monkeypatch: pytest.MonkeyPatch) -> None:
    path = ROOT / "solutions/day3/module"
    monkeypatch.syspath_prepend(str(path))
    requested_state = runpy.run_path(str(path / "robot.py"))["requested_state"]
    assert requested_state(False, True, False).speed == 0.0
    assert requested_state(True, False, True).speed == 0.15
    assert requested_state(True, False, False).angle.degrees() == pytest.approx(90)


def test_translation_and_rotation() -> None:
    # Read the same single-file implementation students start with.
    namespace = runpy.run_path(str(ROOT / "solutions/day1/drive/robot.py"))
    request = cast(ChassisSpeeds, namespace["chassis_request"](1.0, 0.0, 0.0))
    assert request.vx == pytest.approx(0.40)
    assert request.vy == request.omega == 0.0
    d = namespace["HALF_WIDTH"]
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
