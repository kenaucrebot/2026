# Leafcutter ants work together to feed an underground fungus garden. 
# Guide the ants back to their nest – but move too quickly, and you may scatter the leaves they collected

# Goal: The ant is touching the nest, and the leaf fragments are contained within the nest

# Order: mission_one -> mission_fifteen -> mission_six, starting at the left block.
#==============================================================================================================#
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

WHEEL_DIAMETER = 43             # mm
AXLE_TRACK = 114                # mm
DEFAULT_STRAIGHT_SPEED = 150    # mm/s
DEFAULT_STRAIGHT_ACCEL = 563    # mm/s²
DEFAULT_TURN_RATE = 125         # deg/s
DEFAULT_TURN_ACCEL = 565        # deg/s²
LOOP_DELAY = 10                 # ms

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
def m06():  # last part of M1_M15_M6
    drive_base.turn(-45)
    drive_base.straight(220)
    drive_base.turn(45)
    drive_base.straight(425)
    drive_base.turn(-45)
    drive_base.straight(800)
    drive_base.straight(-100)
    drive_base.turn(70)
    drive_base.straight(300)
    drive_base.turn(30)
    drive_base.straight(350)

m06()