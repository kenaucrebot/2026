# Olivia and Michael are studying species that live the rainforest canopy with the help of their forest guide. 
# Help the team deploy equipment to monitor activity high above the forest floor

# Goals: 
#   - The research platform is raised
#   - The camera trap is deployed
#   - The seed is no longer touching the tree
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
EAST_TO_COLUMN = 400     # independent: B1 to column D (200 = column C, 400 = column D)
NORTH_TO_ROW6 = 750      # independent: row 1 up to the platform (stops ~250 mm short)
SHIFT_RIGHT = 100        # after_m08: sideways from M08's tree to the platform
APPROACH = 100           # after_m08: forward from there to the platform
ARM_RAISE = 250          # how far the left arm turns to lift the platform (degrees)
#==============================================================================================================#
#==============================================================================================================#
#==============================================================================================================#
#  WHERE THIS RUN STARTS
#    "independent" = start at the left block (B1, facing right), do M09, drive home.
#    "after_m08"   = run mission_eight (START = "after_m05"), don't touch the robot,
#                    then run this. Drives home at the end (last mission of M05 -> M08 -> M09).
#==============================================================================================================#
START = "independent"

def m09():  # Research Platform
    if START == "independent":
        drive_base.straight(EAST_TO_COLUMN)       # B1 to column D
        drive_base.turn(-90)                      # face up the field
        drive_base.straight(NORTH_TO_ROW6)        # up to the platform
    elif START == "after_m08":
        drive_base.turn(90)                       # face right
        drive_base.straight(SHIFT_RIGHT)          # slide over to the platform
        drive_base.turn(-90)                      # face up the field
        drive_base.straight(APPROACH)             # up to the platform

    left_attachment.run_angle(speed=300, rotation_angle=ARM_RAISE)     # lift the platform
    left_attachment.run_angle(speed=300, rotation_angle=-ARM_RAISE)    # arm back down

    if START == "independent":
        drive_base.straight(-NORTH_TO_ROW6)       # back down to row 1
        drive_base.turn(-90)                      # face left
        drive_base.straight(EAST_TO_COLUMN)       # back into the left base
    elif START == "after_m08":
        drive_base.straight(-(APPROACH + 700))    # back down to row 1 (700 = where M05/M08 left off)
        drive_base.turn(-90)                      # face left
        drive_base.straight(400)                  # column D back to B, into the left base

m09()