# High above the canopy, drones survey the landscape and transmit data back in real time.
# Help the pilot launch the drone to create a LiDAR map of this rainforest ecosystem.

# Goal: Drone is no longer touching the mat
# Bonus: and the LiDAR map is completely flipped over, with the scan marker at least partly in the survey area:

# Order: mission_one -> mission_fifteen -> mission_six, starting at the left block.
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
DIST_TO_DRONE = 700   # mm, from earlier M1 files
ANGLE_TO_HIT = 90     # degrees, a starting guess
#==============================================================================================================#
#==============================================================================================================#
def m01():  # Drone Survey
    drive_base.straight(DIST_TO_DRONE)                                  # measure
    left_attachment.run_angle(speed=400, rotation_angle=ANGLE_TO_HIT)   # knock drone
    # drive_base.straight(-DIST_TO_DRONE)                               # back home

m01()


