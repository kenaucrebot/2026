# =============================================================================
#   ROBOT PROGRAM TEMPLATE  --  FIRST LEGO League
#   Copy this file to start a new robot program.
#
#   Coaches: Mark Smith-Guerrero, Kendall Painley, Ken Aucremanne
# =============================================================================
#
#   HOW TO DRIVE THE ROBOT
#     1. Press the middle button to start the program.
#        You will hear a beep and see the number 1.
#     2. Press LEFT or RIGHT to pick the run number.
#     3. Put the robot in its starting spot (see the list below).
#     4. Press the MIDDLE button. The robot goes!
#     5. When it is done, it beeps and shows a happy face.
#        The number goes up by one, ready for the next run.
#
#     To STOP everything: press the BLUETOOTH button (top right).
#
#   THE RUNS  (fill this in as you add runs)
#     Run  Start from   Missions        What it does                     Ends
#     ---  -----------  --------------  -------------------------------  ----------
#      1   ____ base    ____            ____                             ____
#      2   ____ base    ____            ____                             ____
#
#   STARTING SPOTS
#     LEFT base:  square __, robot facing ____
#     RIGHT base: square __, robot facing ____
#
#   HOW TO USE THIS TEMPLATE (for coaches)
#     1. Add each mission's adjustable numbers in SECTION 2.
#     2. Write each mission's moves in SECTION 5.
#     3. Put missions into runs in SECTION 6, and list the runs in RUNS.
#
# =============================================================================

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait


# =============================================================================
#  SECTION 1: ROBOT SETTINGS
#  Only change these if the robot is rebuilt.
# =============================================================================

WHEEL_DIAMETER = 43     # size of the wheels, in mm
AXLE_TRACK = 114        # distance between the two wheels, in mm

# How fast the robot drives and turns during a run.
DEFAULT_STRAIGHT_SPEED = 150    # driving speed
DEFAULT_STRAIGHT_ACCEL = 563    # how quickly it speeds up
DEFAULT_TURN_RATE = 125         # turning speed
DEFAULT_TURN_ACCEL = 565        # how quickly it starts turning


# =============================================================================
#  SECTION 2: TUNING NUMBERS
#
#  These are the numbers you change while practicing on the mat.
#
#  HOW TO READ THEM
#    - Distances are in millimeters (mm). 10 mm = 1 cm.
#      One square on the mat = 200 mm.
#    - Arm numbers are in degrees. 90 = a quarter turn, 360 = a full turn.
#
#  HOW TO FIX A MISSION
#    - Robot stops TOO SHORT?  Make the distance number BIGGER.
#    - Robot goes TOO FAR?     Make the distance number SMALLER.
#    - Arm doesn't move enough?  Make the arm number BIGGER.
#    - Arm moves too far?        Make the arm number SMALLER.
#    - Change numbers a little at a time (10 or 20), then test again.
#    - Write down what you changed, so you can change it back.
#
#  HOW TO ADD A NUMBER
#    Start the name with the mission number, and say what it does:
#      M01_DRIVE = 700       # how far the robot drives out to the drone
#      M02_ARM_SWING = 180   # how hard the arm hits the seed pod
# =============================================================================

# --- M01 Drone Survey ---

# --- M02 Exploding Seeds ---

# (add more missions here)


# =============================================================================
#  SECTION 3: ROBOT PARTS SETUP  (don't change this)
# =============================================================================

hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)    # Bluetooth button = STOP

left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, WHEEL_DIAMETER, AXLE_TRACK)
drive_base.use_gyro(True)       # keeps the robot driving straight

left_attachment = Motor(Port.C, Direction.CLOCKWISE)     # left arm
right_attachment = Motor(Port.D, Direction.CLOCKWISE)    # right arm

# The speeds Pybricks starts with (useful for code written without team speeds)
ORIGINAL_SETTINGS = drive_base.settings()


# =============================================================================
#  SECTION 4: HELPER MOVES  (don't change this)
# =============================================================================

def team_speeds():
    """Use the team's normal speeds from SECTION 1."""
    drive_base.settings(
        straight_speed=DEFAULT_STRAIGHT_SPEED,
        straight_acceleration=DEFAULT_STRAIGHT_ACCEL,
        turn_rate=DEFAULT_TURN_RATE,
        turn_acceleration=DEFAULT_TURN_ACCEL,
    )


def original_speeds():
    """Use the speeds Pybricks started with."""
    drive_base.settings(*ORIGINAL_SETTINGS)


def set_speed(straight=None, turn=None):
    """Change speed in the middle of a mission. Example: set_speed(straight=80)"""
    drive_base.stop()               # the robot must stop before changing speed
    if straight is not None:
        drive_base.settings(straight_speed=straight)
    if turn is not None:
        drive_base.settings(turn_rate=turn)


def stop_everything():
    """Stop the wheels and both arms."""
    drive_base.stop()
    left_attachment.stop()
    right_attachment.stop()


def wait_for_release():
    """Wait until no buttons are pressed, so one press counts only once."""
    while hub.buttons.pressed():
        wait(10)


def square_up(speed=-100, time=800):
    """Back into a wall for a moment to straighten the robot.
    Use a negative speed to back up, positive to drive forward into a wall."""
    drive_base.drive(speed, 0)
    wait(time)
    drive_base.stop()
    drive_base.reset()
    hub.imu.reset_heading(0)


def zero_arm(motor, speed=-200, duty_limit=40):
    """Push an arm gently against its stop and call that spot 0.
    Example: zero_arm(left_attachment)"""
    motor.run_until_stalled(speed, then=Stop.HOLD, duty_limit=duty_limit)
    motor.reset_angle(0)


def happy_ending():
    """Beep and show a happy face when a run is done."""
    hub.speaker.beep(800, 100)
    hub.display.icon(Icon.HAPPY)
    wait(1000)


# =============================================================================
#  SECTION 5: MISSIONS
#
#  LINKED MISSIONS (each one starts where the one before it ends):
#    (write them here, for example:  M02 -> M03)
#  To run a mission BY ITSELF, use its "GO HOME" lines (remove the #).
#
#  Turns: positive = RIGHT, negative = LEFT. 90 = a quarter turn.
#  Replace hub.speaker.beep() with the mission's moves.
# =============================================================================

def m01():  # Drone Survey
    # Starts: ____   Ends: ____
    hub.speaker.beep()

    # --- GO HOME (only if running M01 by itself) ---
    # drive_base.straight(-___)                     # back into base


def m02():  # Exploding Seeds
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m03():  # Flip the Rock
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m04():  # Lucky Leaves
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m05():  # Reaching Roots
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m06():  # Leafcutter Frenzy
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m07():  # Humongous Fungus
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m08():  # Tangled
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m09():  # Research Platform
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m10():  # Fragile Microhabitats
    # No moves! We get these points by NOT bumping the spider and snail homes.
    pass


def m11():  # Window to the Past
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m12():  # Forest Elder
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m13():  # Keystone Species
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m14():  # Seeds of Renewal
    # Starts: ____   Ends: ____
    hub.speaker.beep()


def m15():  # Biocentric Architecture
    # Starts: ____   Ends: ____
    hub.speaker.beep()


# =============================================================================
#  SECTION 6: RUNS
#  A run is one trip out from base. Each run does its missions in order.
#  Replace hub.speaker.beep() with mission calls, for example:
#      m02()
#      m03()
# =============================================================================

def run_1():    # ____ base: ____
    hub.speaker.beep()


def run_2():    # ____ base: ____
    hub.speaker.beep()


def run_3():    # ____ base: ____
    hub.speaker.beep()


def run_4():    # ____ base: ____
    hub.speaker.beep()


def run_5():    # ____ base: ____
    hub.speaker.beep()


# The order of the runs on the hub's screen.
# To skip a run, remove it from this list. To add one, write run_6() above
# and add it here.
RUNS = [run_1, run_2, run_3, run_4, run_5]


# =============================================================================
#  SECTION 7: THE MENU  (don't change this)
# =============================================================================

def start_run(run):
    """Get ready, do the run, then clean up."""
    team_speeds()
    drive_base.reset()              # start measuring from here
    hub.imu.reset_heading(0)        # the way the robot faces now = straight ahead
    run()
    stop_everything()
    team_speeds()
    happy_ending()


def main():
    current = 0
    hub.speaker.beep(600, 100)      # "I'm ready" beep
    wait_for_release()

    while True:
        hub.display.number(current + 1)     # show the run number

        # Wait for a button press
        pressed = ()
        while not pressed:
            pressed = hub.buttons.pressed()
            wait(10)
        wait_for_release()

        if Button.RIGHT in pressed:         # next run
            current = (current + 1) % len(RUNS)
            hub.speaker.beep(600, 60)
        elif Button.LEFT in pressed:        # previous run
            current = (current - 1) % len(RUNS)
            hub.speaker.beep(500, 60)
        elif Button.CENTER in pressed:      # GO!
            hub.speaker.beep(800, 100)
            start_run(RUNS[current])
            current = (current + 1) % len(RUNS)


main()