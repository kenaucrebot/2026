# Some trees use a unique strategy to disperse their seeds. 
# Release the seeds from the seed pod, propelling them to new ground

# Goal: Seeds no longer touching the stalk

# Mission Two starts at ?left starting block? and moves to D3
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
EAST_TO_D = 400          # B1 to column D
NORTH_TO_ROW3 = 300      # row 1 to row 3 (400 mm), stopping ~100 mm short of the pod
ARM_SWING = 180          # how far the left arm swings to knock the seeds
#==============================================================================================================#
#==============================================================================================================#
def m02():  # Exploding Seeds
    drive_base.straight(EAST_TO_D)      # drive right along row 1
    drive_base.turn(-90)                # turn left, now facing up the field
    drive_base.straight(NORTH_TO_ROW3)  # approach the seed pod
    left_attachment.run_angle(speed=600, rotation_angle=ARM_SWING)    # strike the pod
    left_attachment.run_angle(speed=400, rotation_angle=-ARM_SWING)   # arm back up

m02()