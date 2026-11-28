# Climbing vines have wrapped tightly around this tree.
# Gently untangle them so the tree has space and sunlight to grow again

# Goal: The vine is touching the mat

# Mission Eight starts at ?left starting block? and moves to {C-or-D}6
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

EAST_TO_COLUMN = 200     # independent: 200 = column C, 300 = between C and D, 400 = column D
NORTH_TO_ROW6 = 750      # independent: row 1 up to the tree (stops ~250 mm short)
SHIFT_RIGHT = 100        # after_m05: sideways from M05's model to this tree
APPROACH = 100           # after_m05: forward from there to the tree
ARM_PULL = 200           # how far the left arm swings down to pull the vine (degrees)
#==============================================================================================================#
#==============================================================================================================#
#==============================================================================================================#
#  WHERE THIS RUN STARTS
#    "independent" = start at the left block (B1, facing right), do M08, drive home.
#    "after_m05"   = run mission_five (RETURN_HOME = False), don't touch the robot,
#                    then run this. Ends near the tree so mission_nine can follow.
#==============================================================================================================#
START = "independent"

def m08():  # Tangled
    if START == "independent":
        drive_base.straight(EAST_TO_COLUMN)       # B1 to the tree's column
        drive_base.turn(-90)                      # face up the field
        drive_base.straight(NORTH_TO_ROW6)        # up to the tree
    elif START == "after_m05":
        drive_base.turn(90)                       # face right
        drive_base.straight(SHIFT_RIGHT)          # slide over to the tree
        drive_base.turn(-90)                      # face up the field
        drive_base.straight(APPROACH)             # up to the tree

    left_attachment.run_angle(speed=300, rotation_angle=ARM_PULL)     # pull the vine down
    drive_base.straight(-50)                                          # drag it free
    left_attachment.run_angle(speed=300, rotation_angle=-ARM_PULL)    # arm back up

    if START == "independent":
        drive_base.straight(-(NORTH_TO_ROW6 - 50))    # back straight home
    elif START == "after_m05":
        drive_base.straight(-(APPROACH - 50))         # back to M05's row; mission_nine picks up here

m08()