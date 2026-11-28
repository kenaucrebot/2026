# Rainforest plants stretch their roots far and wide, reaching resources and forming connections with
# nearby organisms. Help this plant cross the forest boundary in search of symbiosis

# Goal: The plant root is Partially extended OR Completely extended

# Mission Five starts at the left starting block (B1, facing right) and moves to {B-or-C}6.
# END = "home" drives back to base; END = "before_m08" stops so mission_eight can follow.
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
NORTH_TO_ROW6 = 750      # row 1 to row 6; stops ~250 mm short so the robot ends just in front of the model
PUSH = 100               # extra slow push to extend the root
EAST_TO_COLUMN = 200     # 200 = column C, 0 = column B
#==============================================================================================================#
#==============================================================================================================#
#==============================================================================================================#
#  HOW THIS RUN ENDS
#    "home"       = drive straight back to the left base (testing M05 on its own).
#    "before_m08" = back off the model and stop. Then run mission_eight with
#                   START = "after_m05" without touching the robot.
#==============================================================================================================#
END = "home"

def m05():  # Reaching Roots
    drive_base.straight(EAST_TO_COLUMN)             # B1 to the model's column
    drive_base.turn(-90)                            # face up the field
    drive_base.straight(NORTH_TO_ROW6)              # up to the model

    drive_base.settings(straight_speed=80)          # slow down for the push
    drive_base.straight(PUSH)                       # push the root out
    drive_base.settings(*ORIGINAL_SETTINGS)         # back to normal speed

    if END == "home":
        drive_base.straight(-(NORTH_TO_ROW6 + PUSH))    # back straight home
    elif END == "before_m08":
        drive_base.straight(-150)                       # back off the model; mission_eight starts here

m05()