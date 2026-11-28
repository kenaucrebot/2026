# Roots help to tell the long history of the rainforest. Open the root window and document what you see

# Goal: The root cover is down, touching the mat

# Mission Eleven starts where Mission Seven ends (VERSION "after_m07", right side)
#   or where Mission One ends (VERSION "after_m01", left side), and moves to {G-or-H}{3-or-4}
#==============================================================================================================#
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

WHEEL_DIAMETER = 43         # mm
AXLE_TRACK = 114            # mm
DEFAULT_STRAIGHT_SPEED = 150    # mm/s
DEFAULT_STRAIGHT_ACCEL = 563    # mm/s²
DEFAULT_TURN_RATE = 125         # deg/s
DEFAULT_TURN_ACCEL = 565        # deg/s²
LOOP_DELAY = 10             # ms

hub.system.set_stop_button(Button.BLUETOOTH)

left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, wheel_diameter=WHEEL_DIAMETER, axle_track=AXLE_TRACK)
drive_base.use_gyro(True)
left_attachment = Motor(Port.C, Direction.CLOCKWISE)
right_attachment = Motor(Port.D, Direction.CLOCKWISE)

ORIGINAL_SETTINGS = drive_base.settings()
#==============================================================================================================#
#==============================================================================================================#
#==============================================================================================================#
#  WHICH VERSION TO RUN
#    "after_m07" = from M7_M11_Final. Run mission_seven, don't touch the robot,
#                  then run this file. Uses the left arm.
#    "after_m01" = from M1_M6_code. Run mission_one, don't touch the robot,
#                  then run this file. Drives over and rams the root cover. No arm.
#==============================================================================================================#
VERSION = "after_m07"

def m11():  # Window to the Past
    if VERSION == "after_m07":
        left_attachment.run_angle(speed=400, rotation_angle=425)
        drive_base.turn(-45)
        drive_base.straight(100)
        left_attachment.run_angle(speed=400, rotation_angle=-175)
        drive_base.straight(-340)

    elif VERSION == "after_m01":
        drive_base.settings(150, 400, 60, 250)
        drive_base.straight(-150)
        drive_base.turn(-90)
        drive_base.straight(590)
        drive_base.turn(90)
        drive_base.straight(440)
        drive_base.turn(-45)

        # Ram the root cover. Comment out these 4 lines to check alignment first.
        drive_base.drive(500, 0)    # 500 mm/s forward
        wait(650)                   # for 650 ms
        drive_base.brake()
        drive_base.straight(-60)    # back off

m11()