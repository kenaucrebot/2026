# Researchers must work carefully when exploring protected ecosystems. 
# Move through the area without damaging these tiny creature’s homes

# Goals:
#   - The spider habitat is in its original starting position
#   - The snail habitat is in its original starting position

# Mission Ten has no robot moves. The points come from NOT disturbing the habitats.
# Habitats: one near D6 (next to M09), one near {E-or-F}{3-or-4} (in the middle of the field).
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
# No moves. After testing any mission near the habitats, check that neither one moved.
#   Near D6: mission_five, mission_eight, mission_nine
#   Near E/F: mission_one ("after_m01" route to M11), mission_six, mission_eleven, mission_fifteen (E4 dock)

def m10():  # Fragile Microhabitats
    hub.speaker.beep()
m10()