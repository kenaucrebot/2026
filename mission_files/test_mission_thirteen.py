# Keystone species bring balance to their ecosystem and shape the forest around them. 
# Your team must build and deliver a keystone species to this newly protected habitat

# Goal: Your team’s keystone species is on the restoration platform, and the young trees are raised

# Mission Thirteen starts at ?right starting block? and moves to J{5-or-6}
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
NORTH_TO_ROW6 = 800      # row 1 up to the dock: 800 = row 6, 600 = row 5
EAST_TO_DOCK = 100       # column I over to the dock in column J
ARM_DROP = 180           # how far the left arm turns to set the keystone species down (degrees)
#==============================================================================================================#
#==============================================================================================================#
def m13():  # Keystone Species
    drive_base.straight(NORTH_TO_ROW6)        # up column I
    drive_base.turn(90)                       # turn right, now facing the right wall
    drive_base.straight(EAST_TO_DOCK)         # up to the restoration platform

    left_attachment.run_angle(speed=200, rotation_angle=ARM_DROP)     # lower the keystone species onto the platform (slowly)
    drive_base.straight(-EAST_TO_DOCK)        # back away, leaving it there
    left_attachment.run_angle(speed=400, rotation_angle=-ARM_DROP)    # arm back up

    drive_base.turn(-90)                      # face up the field again
    drive_base.straight(-NORTH_TO_ROW6)       # back straight home to the right base

m13()