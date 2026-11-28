# Hidden in plain sight, the katydid camouflages with its leafy surroundings. 
# Collect as many leaves as you can without disturbing this master of disguise.

# Goal: One leaf is completely removed, no longer touching the nest
# Bonus: and the second leaf is completely removed, no longer touching the nest, with the katydid in its original starting position

# Mission Four starts at the left starting block, goes to A6, and returns to the left base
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
NORTH_TO_ROW6 = 800      # row 1 to row 6 is 1000 mm; stop ~200 mm short so the robot fits
WEST_TO_A = 100          # column B to the leaves in column A (half a square)
ARM_COLLECT = 180        # how far the left arm turns to scoop the leaves (degrees)
#==============================================================================================================#
#==============================================================================================================#
def m04():  # Lucky Leaves
    drive_base.turn(-90)                  # turn left, now facing up the field
    drive_base.straight(NORTH_TO_ROW6)    # drive up column B
    drive_base.turn(-90)                  # turn left, now facing the left wall
    drive_base.straight(WEST_TO_A)        # ease up to the leaves (gently: don't bump the katydid)
    left_attachment.run_angle(speed=300, rotation_angle=ARM_COLLECT)    # scoop leaves
    drive_base.straight(-WEST_TO_A)       # back away, holding the leaves
    drive_base.turn(-90)                  # turn left, now facing down toward base
    drive_base.straight(NORTH_TO_ROW6)    # home to the left base

m04()