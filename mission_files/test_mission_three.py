# Many creatures thrive just below the surface.
# Flip the rock to discover what’s living underneath but leave no trace by placing it back the way you found it.

# Goal: The research flag is down
# Bonus: and the rock has been returned to its original starting position

#  WHERE THIS RUN STARTS
#    "after_m02" = run mission_two, don't touch the robot, then run this file.
#    "from_base" = start in B1 facing right, like mission_two.
# Ends in the left base (Run 1 ends left). Rock is at A4.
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
NORTH_TO_ROW4 = 200      # row 3 to row 4 (1 square)
WEST_TO_A = 500          # column D to column A (3 squares = 600 mm), stopping ~100 mm short of the rock
ARM_FLIP = 270           # how far the left arm turns to flip the rock (degrees)
SOUTH_TO_BASE = 400      # row 4 back down to row 2, in the left base
#==============================================================================================================#
#==============================================================================================================#
START = "after_m02"

def m03():  # Flip the Rock
    if START == "from_base":
        drive_base.straight(400)
        drive_base.turn(-90)
        drive_base.straight(300)

    drive_base.straight(NORTH_TO_ROW4)
    drive_base.turn(-90)
    drive_base.straight(WEST_TO_A)
    left_attachment.run_angle(speed=300, rotation_angle=ARM_FLIP)
    left_attachment.run_angle(speed=300, rotation_angle=-ARM_FLIP)
    drive_base.turn(-90)
    drive_base.straight(SOUTH_TO_BASE)

m03()