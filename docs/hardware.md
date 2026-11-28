# Hardware inventory and CAN map

Evidence comes from local `TemplateProjectPython/python-boilerplate` at
`0a1c7c419ef9f0d0ffa3dc972b84bb98d17105ed`, especially `constants.py`,
`configs.py`, `robot_specific_constants.py` and `subsystems/`. Record the
training robot and observed labels beside these reference values before enabling.

| Device | Reference assignment |
| --- | --- |
| BUBBLES swerve FL / FR / BL / BR | REV SparkMax drive/turn CAN 2/3, 4/5, 6/7, 8/9 |
| BUBBLES absolute encoders | CTRE CANcoder 10, 11, 12, 13; clockwise angle offsets −151.875°, −81.125°, −136.04°, 39.20° |
| EVA absolute encoders | WPILib duty cycle DIO 2, 3, 6, 1; offsets 307.4°, 358.3°, 278.1°, 177.4° |
| Intake deploy | REV brushless SparkMax CAN 20, 20 A configured, brake, non-inverted, 0.5 s ramp |
| Intake retracted switch | DIO 9, active-low |
| Intake roller / hopper | CTRE Talon SRX CAN 22 / Victor SPX CAN 23 |
| Shooter | SparkMax leaders/followers CAN 30/31 and 40/41; SparkMax feeders 32/42; SparkFlex vent 21 |
| Optional climber (reference disabled) | SparkMax CAN 50 |
| Heading / vision | navX on MXP SPI / Limelight over NetworkTables |
| Driver Station controllers | Driver 0, auxiliary 1, reset 2, system-test 3 |

BUBBLES and EVA use half-widths 0.2794 m and 0.3048 m respectively in the
reference. Lab swerve code is **BUBBLES only**, pending verification of the
training chassis. It uses WPILib +Y left. The source labels FL and BL with
negative Y, so compare corner IDs and rotation signs on blocks before driving.
The lab reads CANcoder configuration, normalizes direction to clockwise and
locks out steering if a magnet offset was already programmed. The robot code
subtracts its own chassis offset from the resulting absolute angle.

Swerve retains the source’s 50 A drive and 20 A turn Smart Current Limits, 4 in
wheel diameter, 8.14 reduction, and steering conversion based on `150 // 7`.
These are reference settings to verify. Lab commands cap wheel requests at
0.45 m/s and REV closed-loop output at 25% drive and 20% turn. Day 2 clamps
retract output to −0.08 through 0.0. Verify whether that low output moves the
mechanism before deciding how to proceed. Spark configurations apply without
persisting to flash.

Record on site: robot identity ____ · roboRIO model ____ · radio ____ · power
distribution ____ · motor models ____ · firmware ____ · breaker ratings ____
· observed CAN/DIO deviations ____ · approved operating limits ____ · verified
by/date ____.
