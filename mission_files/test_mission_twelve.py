# Once a towering giant, this aging tree now bends beneath its own weight. 
# Add a support to stabilize the tree for years to come

# Goals:
#   - The cane is completely raised, touching the tree
#   - The support tie is around the post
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
#  WHERE THIS RUN STARTS
#    "after_m07" = run mission_seven (VERSION = "before_m12"), don't touch the
#                  robot, then run this file.
#    "from_base" = start from Mission Seven's launch spot in the right base.
#                  The robot first drives out to where M07 would have ended.
#==============================================================================================================#
START = "after_m07"

def m12():  # Forest Elder, from the old main.py
    if START == "from_base":
        # M07's "before_m12" version ends 260 mm straight out from its launch spot
        # (575 - 70 + 75 - 320 = 260), with no turns, so drive out the same distance.
        drive_base.straight(260)

    drive_base.turn(48)
    drive_base.straight(220)
    drive_base.turn(-50)
    drive_base.straight(-100)
    drive_base.turn(75)
    drive_base.turn(25)

m12()