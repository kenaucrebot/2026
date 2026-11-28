# A thriving rainforest relies on its plant diversity.
# Place the seeds your team has collected in the soil and watch as they take root

# Goal: Seeds are contained within the replantation station
# Bonus: and are touching the mat

# Mission Fourteen starts at ?right starting block? and moves to G1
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
WEST_TO_DOCK = 300       # column I over to the G1 dock, stopping ~100 mm short
ARM_DUMP = 180           # how far the left arm tips to drop the seeds (degrees)
#==============================================================================================================#
#==============================================================================================================#
def m14():  # Seeds of Renewal
    drive_base.turn(-90)                      # turn left, now facing along row 1 toward the middle
    drive_base.straight(WEST_TO_DOCK)         # up to the replantation station

    left_attachment.run_angle(speed=200, rotation_angle=ARM_DUMP)     # tip the seeds in
    wait(500)                                                         # let them settle
    left_attachment.run_angle(speed=400, rotation_angle=-ARM_DUMP)    # arm back up

    drive_base.straight(-WEST_TO_DOCK)        # back to the right base
    drive_base.turn(90)                       # face up the field again, like at the start

m14()