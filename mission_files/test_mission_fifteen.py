# Thoughtful design creates harmony between humans and the natural world. 
# Modify the building to create homes for wildlife, restore soil health, and bring natural light to green spaces

# Goals:
#   - The nesting canopy is raised
#   - The garden skylight is completely in
#   - The compost hatch is completely opened, touching the mat

# VERSION "alone":     starts from its own spot in base (TODO: confirm where) and moves to the E4 dock.
# VERSION "after_m01": order is mission_one -> mission_fifteen -> mission_six, starting at the left block.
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
#==============================================================================================================#
#==============================================================================================================#
#==============================================================================================================#
#  WHICH VERSION TO RUN
#    "alone"     = from the M15 file. Starts from its own spot in base.
#    "after_m01" = from M1_M15_M6. Run mission_one (with the back-home line
#                  commented out), don't touch the robot, then run this file.
#                  mission_six starts where this version ends.
#==============================================================================================================#
VERSION = "alone"

def m15():  # Biocentric Architecture
    if VERSION == "alone":
        drive_base.turn(-47)
        drive_base.straight(515)
        drive_base.turn(-45)
        drive_base.straight(45)
        left_attachment.run_angle(speed=400, rotation_angle=900)
        drive_base.straight(10)
        left_attachment.run_angle(speed=400, rotation_angle=-900)
        drive_base.straight(-20)

    elif VERSION == "after_m01":
        drive_base.straight(-180)
        drive_base.turn(-90)
        drive_base.straight(430)
        left_attachment.run_angle(speed=400, rotation_angle=320)
        drive_base.turn(90)
        drive_base.straight(140)
        drive_base.straight(-200)
        left_attachment.run_angle(speed=400, rotation_angle=-310)

m15()