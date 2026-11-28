# Mycelium is the vast, underground network of fungus beneath the rainforest floor. 
# Form a new connection between the mycelium and a neighboring tree root

# Goal: The mycelium is completely extended
# Bonus: and a connection is formed between one team’s extended mycelium and the opposing team’s fully extended plant root

# Mission Seven starts at the right starting block and moves to {H-or-I}6.
# Pick VERSION below: "final" before mission_eleven, "before_m12" before mission_twelve.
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
#    "final"      = from M7_M11_Final. mission_eleven (VERSION "after_m07") starts where this ends.
#    "before_m12" = from the old main.py. mission_twelve (START "after_m07") starts where this ends.
#    "hook"       = from M7_Hook. A different approach; nothing follows it yet.
#==============================================================================================================#
VERSION = "final"

def m07():  # Humongous Fungus
    if VERSION == "final":
        left_attachment.run_angle(speed=400, rotation_angle=360)
        drive_base.straight(575)
        left_attachment.run_angle(speed=400, rotation_angle=-150)
        drive_base.straight(-75)
        drive_base.straight(75)
        drive_base.straight(-275)

    elif VERSION == "before_m12":
        left_attachment.run_angle(speed=400, rotation_angle=425)
        drive_base.straight(575)
        left_attachment.run_angle(speed=400, rotation_angle=-175)
        drive_base.straight(-70)
        drive_base.straight(75)
        left_attachment.run_angle(speed=400, rotation_angle=-100)
        drive_base.straight(-320)

    elif VERSION == "hook":
        drive_base.straight(250)
        drive_base.turn(25)
        left_attachment.run_angle(speed=400, rotation_angle=440)
        drive_base.straight(85)
        drive_base.turn(55)
        drive_base.straight(-150)
        left_attachment.run_angle(speed=400, rotation_angle=-400)

m07()