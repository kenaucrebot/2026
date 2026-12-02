# =============================================================================
#   BIOGLOW ROBOT PROGRAM  --  FIRST LEGO League
#   Load THIS file into Pybricks to run the robot.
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
#   THE RUNS
#     Run  Start from   Missions        What it does                     Ends
#     ---  -----------  --------------  -------------------------------  ----------
#      1   LEFT base    M02, M03        Exploding Seeds + Flip the Rock  LEFT base
#      2   LEFT base    M04             Lucky Leaves                     LEFT base
#      3*  LEFT base    M01, M15, M06   Drone + Building + Leafcutters   right edge
#      4*  RIGHT base   M07, M11        Fungus + Window to the Past      near base
#      5   RIGHT base   M13             Keystone Species                 RIGHT base
#      6   LEFT base    M05, M08, M09   Roots + Tangled + Research       LEFT base
#      7   RIGHT base   M14             Seeds of Renewal                 RIGHT base
#      8*  RIGHT base?  M12             Forest Elder (ring)              on the field
#      9*  LEFT base?   M15             Building, from the back side     near base
#
#     * = NEW (Dec 2026). Updated from the teammates' newest files:
#           Run 3  <- M1_M15(front)_M6.txt
#           Run 4  <- M7_M11.txt
#           Run 8  <- M12_Ring.txt
#           Run 9  <- M15_backside 2.txt
#         Search this file for "NEW (Dec 2026)" to find every change.
#
#     Run 3 and Run 9 BOTH do M15. Pick one and remove the other from RUNS.
#
#     Not in a run: M10 (no moves, just don't bump the habitats)
#     Old versions kept but not in a run: m11_old_bump (old Run 8),
#     m12_old (old end of Run 4).
#
#   STARTING SPOTS
#     LEFT base:  square B1, robot facing RIGHT (along the bottom row)
#     RIGHT base: square I1, robot facing UP the field
#
#   TO-DO LIST
#     [ ] Confirm the starting spots above on the real mat. Everything depends on them.
#     [ ] M02-M05, M08, M09, M13, M14 are NEW and have never been run. Tune them.
#     [ ] Most arm numbers are guesses until the attachments are built.
#     [ ] Runs 3 and 8 end OUTSIDE a base. Check the rules about touching the robot.
#     [ ] NEW: Which base do Run 8 (M12 ring) and Run 9 (M15 back side) start from?
#     [ ] NEW: Pick ONE M15: front (Run 3) or back side (Run 9).
#     [ ] NEW: Runs 4, 8, 9 leave the arm off from where it started
#              (+110, +40, +100 degrees). Reset the arm before the next run?
#     [ ] After every run, check the spider and snail habitats weren't bumped (M10).
#
#   MISSIONS
#     [ ] M01  Decide if the arm is needed to launch the drone (M01_ARM_SWING).
#     [ ] M02  Build the arm attachment, then tune M02_ARM_SWING.
#     [ ] M03  Test flipping the rock AND flipping it back. Check it gets home.
#     [ ] M04  Make sure the robot doesn't bump the katydid.
#     [ ] M05  Check whether the root needs a push or an arm.
#     [ ] M06  Ends outside a base. GO HOME lines need new numbers (drive is now 400).
#     [x] M07  Settled: the M7_M11 version is the tested one.
#     [ ] M08  Check the vine ends up touching the mat.
#     [ ] M09  Add the camera trap and the seed (only the platform is done).
#     [x] M11  Now done right after M07 (Run 4). Old bump route kept as m11_old_bump.
#     [x] M12  Replaced by the ring version (Run 8). Old one kept as m12_old.
#     [ ] M13  Build the keystone species (bag 20). Check the dock (J6 or J5).
#     [ ] M14  Check the dock (G1 or E4). Load the seeds before starting.
#     [x] M15  Settled: front version now uses +385 / -385.
#
#
# =============================================================================

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# =============================================================================
#  SECTION 1: ROBOT SETTINGS
#  Only change these if the robot is rebuilt.
# =============================================================================

WHEEL_DIAMETER = 43  # size of the wheels, in mm
AXLE_TRACK = 114  # distance between the two wheels, in mm

# How fast the robot drives and turns during a run.
DEFAULT_STRAIGHT_SPEED = 150  # driving speed
DEFAULT_STRAIGHT_ACCEL = 563  # how quickly it speeds up
DEFAULT_TURN_RATE = 125  # turning speed
DEFAULT_TURN_ACCEL = 565  # how quickly it starts turning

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
#  MISSIONS THAT FOLLOW EACH OTHER
#    Some missions start where the one before ended (like Run 6:
#    Roots -> Tangled -> Research). If you change the first one,
#    the next one may need fixing too. Test the whole run.
# =============================================================================

# --- M01 Drone Survey (Run 3) ---
M01_DRIVE = 700  # how far the robot drives out to the drone
M01_ARM_SWING = 0  # arm swing to knock the drone (0 = don't use the arm)

# --- M02 Exploding Seeds (Run 1) ---
M02_DRIVE_RIGHT = 400  # how far it drives along the bottom row
M02_DRIVE_UP = 300  # how far it drives up to the seed pod
M02_ARM_SWING = 180  # how hard the arm hits the seed pod

# --- M03 Flip the Rock (Run 1, right after M02) ---
M03_DRIVE_UP = 200  # how far it drives up after the seed pod
M03_DRIVE_LEFT = 500  # how far it drives left to the rock
M03_ARM_FLIP = 270  # how far the arm turns to flip the rock
M03_DRIVE_HOME = 400  # how far it drives back down to base

# --- M04 Lucky Leaves (Run 2) ---
M04_DRIVE_UP = 800  # how far it drives up the left side
M04_DRIVE_LEFT = 100  # how far it creeps toward the leaves (go gently!)
M04_ARM_SCOOP = 180  # how far the arm turns to grab the leaves

# --- M05 Reaching Roots (Run 6) ---
M05_DRIVE_RIGHT = 200  # how far it drives along the bottom row
M05_DRIVE_UP = 750  # how far it drives up to the plant
M05_PUSH = 100  # how far it pushes the root out
M05_PUSH_SPEED = 80  # how slowly it pushes (smaller = slower and gentler)
M05_BACK_OFF = 150  # how far it backs away after pushing

# --- M08 Tangled (Run 6, right after M05) ---
M08_SLIDE_RIGHT = 100  # how far it moves right to line up with the tree
M08_DRIVE_UP = 100  # how far it drives up to the tree
M08_ARM_PULL = 200  # how far the arm pulls the vine down
M08_DRAG = 50  # how far it backs up to pull the vine free

# --- M09 Research Platform (Run 6, right after M08) ---
M09_SLIDE_RIGHT = 100  # how far it moves right to line up with the platform
M09_DRIVE_UP = 100  # how far it drives up to the platform
M09_ARM_LIFT = 250  # how far the arm turns to lift the platform

# --- M11 Window to the Past (Run 8) ---
M11_DRIVE_OUT = 550  # how far it drives along the bottom row (stop BEFORE the drone!)
M11_RAM_SPEED = 500  # how fast it bumps the root cover
M11_RAM_TIME = 650  # how long it bumps, in milliseconds (1000 = 1 second)
M11_BACK_OFF = 60  # how far it backs away after the bump

# --- M13 Keystone Species (Run 5) ---
M13_DRIVE_UP = 800  # how far it drives up the right side (600 if the dock is lower)
M13_DRIVE_RIGHT = 100  # how far it drives over to the platform
M13_ARM_DROP = 180  # how far the arm lowers the keystone species

# --- M14 Seeds of Renewal (Run 7) ---
M14_DRIVE_LEFT = 300  # how far it drives along the bottom row to the station
M14_ARM_TIP = 180  # how far the arm tips to drop the seeds

# --- M06, M07, M11 (Run 4), M12, M15 ---
# These were written and tested by teammates. Their numbers are inside
# the missions in SECTION 5. Ask a coach before changing them.

# =============================================================================
#  SECTION 3: ROBOT PARTS SETUP
# =============================================================================
hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)  # Bluetooth button = STOP

left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, WHEEL_DIAMETER, AXLE_TRACK)
drive_base.use_gyro(True)  # keeps the robot driving straight

left_attachment = Motor(Port.C, Direction.CLOCKWISE)  # left arm
right_attachment = Motor(Port.D, Direction.CLOCKWISE)  # right arm

# The speeds the teammates' missions were tested with
ORIGINAL_SETTINGS = drive_base.settings()


# =============================================================================
#  SECTION 4: HELPER MOVES
# =============================================================================

def team_speeds():
    """Use the team's normal speeds from SECTION 1."""
    drive_base.settings(
        straight_speed=DEFAULT_STRAIGHT_SPEED,
        straight_acceleration=DEFAULT_STRAIGHT_ACCEL,
        turn_rate=DEFAULT_TURN_RATE,
        turn_acceleration=DEFAULT_TURN_ACCEL,
    )


def teammate_speeds():
    """Use the speeds the teammates' missions were tested with."""
    drive_base.settings(*ORIGINAL_SETTINGS)


def stop_everything():
    """Stop the wheels and both arms."""
    drive_base.stop()
    left_attachment.stop()
    right_attachment.stop()


def wait_for_release():
    """Wait until no buttons are pressed, so one press counts only once."""
    while hub.buttons.pressed():
        wait(10)


def happy_ending():
    """Beep and show a happy face when a run is done."""
    hub.speaker.beep(800, 100)
    hub.display.icon(Icon.HAPPY)
    wait(1000)


# =============================================================================
#  SECTION 5: MISSIONS
#
#  LINKED MISSIONS (each one starts where the one before it ends):
#    M02 -> M03     M01 -> M15 -> M06     M07 -> M11     M05 -> M08 -> M09
#  To run a mission BY ITSELF, use its "GO HOME" lines (remove the #).
#
#  Turns: positive = RIGHT, negative = LEFT. 90 = a quarter turn.
# =============================================================================

def m01():  # Drone Survey
    # Starts: LEFT base.   Ends: out on the bottom row (M15 starts here).
    drive_base.straight(M01_DRIVE)
    if M01_ARM_SWING != 0:
        left_attachment.run_angle(400, M01_ARM_SWING)

    # --- GO HOME (only if running M01 by itself) ---
    # if M01_ARM_SWING != 0:
    #     left_attachment.run_angle(400, -M01_ARM_SWING)   # arm back
    # drive_base.straight(-M01_DRIVE)                      # back into LEFT base


def m02():  # Exploding Seeds
    # Starts: LEFT base.   Ends: in front of the seed pod (M03 starts here).
    drive_base.straight(M02_DRIVE_RIGHT)  # drive along the bottom row
    drive_base.turn(-90)  # turn LEFT to face up
    drive_base.straight(M02_DRIVE_UP)  # drive up to the seed pod
    left_attachment.run_angle(600, M02_ARM_SWING)  # hit the pod (fast)
    left_attachment.run_angle(400, -M02_ARM_SWING)  # arm back up

    # --- GO HOME (only if running M02 by itself) ---
    # drive_base.straight(-M02_DRIVE_UP)            # back down to the bottom row
    # drive_base.turn(90)                           # turn RIGHT
    # drive_base.straight(-M02_DRIVE_RIGHT)         # back into LEFT base


def m03():  # Flip the Rock
    # Starts: where M02 ends.   Ends: LEFT base.
    drive_base.straight(M03_DRIVE_UP)  # drive up one row
    drive_base.turn(-90)  # turn LEFT to face the wall
    drive_base.straight(M03_DRIVE_LEFT)  # drive to the rock
    left_attachment.run_angle(300, M03_ARM_FLIP)  # flip the rock over
    left_attachment.run_angle(300, -M03_ARM_FLIP)  # flip it back (bonus!)
    drive_base.turn(-90)  # turn LEFT to face home
    drive_base.straight(M03_DRIVE_HOME)  # drive home


def m04():  # Lucky Leaves
    # Starts: LEFT base.   Ends: LEFT base.
    drive_base.turn(-90)  # turn LEFT to face up
    drive_base.straight(M04_DRIVE_UP)  # drive up the left side
    drive_base.turn(-90)  # turn LEFT to face the wall
    drive_base.straight(M04_DRIVE_LEFT)  # creep up to the leaves
    left_attachment.run_angle(300, M04_ARM_SCOOP)  # grab the leaves
    drive_base.straight(-M04_DRIVE_LEFT)  # back away with the leaves
    drive_base.turn(-90)  # turn LEFT to face home
    drive_base.straight(M04_DRIVE_UP)  # drive home


def m05():  # Reaching Roots
    # Starts: LEFT base.   Ends: near the plant (M08 starts here).
    drive_base.straight(M05_DRIVE_RIGHT)  # drive along the bottom row
    drive_base.turn(-90)  # turn LEFT to face up
    drive_base.straight(M05_DRIVE_UP)  # drive up to the plant
    drive_base.stop()  # must stop before changing speed
    drive_base.settings(straight_speed=M05_PUSH_SPEED)
    drive_base.straight(M05_PUSH)  # push the root out, slowly
    drive_base.stop()  # must stop before changing speed
    team_speeds()
    drive_base.straight(-M05_BACK_OFF)  # back away

    # --- GO HOME (only if running M05 by itself) ---
    # drive_base.straight(-(M05_DRIVE_UP + M05_PUSH - M05_BACK_OFF))  # back down
    # drive_base.turn(90)                           # turn RIGHT
    # drive_base.straight(-M05_DRIVE_RIGHT)         # back into LEFT base


def m06():  # Leafcutter Frenzy (teammates' mission)
    # Starts: where M15 ends.   Ends: right side of the field (NOT in a base).
    # NEW (Dec 2026): from M1_M15(front)_M6.txt. Long drive is now 400 (was 800).
    drive_base.turn(-45)
    drive_base.straight(220)
    drive_base.turn(45)
    drive_base.straight(425)
    drive_base.turn(-45)
    drive_base.straight(400)  # NEW: was 800
    drive_base.straight(-100)
    drive_base.turn(70)
    drive_base.straight(300)
    drive_base.turn(30)
    drive_base.straight(350)

    # --- GO HOME to the RIGHT base (not tested; numbers were for the old 800 drive) ---
    # drive_base.turn(35)                          # turn RIGHT to face down the field
    # drive_base.straight(450)                      # drive down into RIGHT base


def m07():  # Humongous Fungus (teammates' mission)
    # Starts: RIGHT base.   Ends: 300 mm out from base (M11 starts here).
    # NEW (Dec 2026): from M7_M11.txt (same as the "final" version).
    left_attachment.run_angle(400, 360)
    drive_base.straight(575)
    left_attachment.run_angle(400, -150)
    drive_base.straight(-75)
    drive_base.straight(75)
    drive_base.straight(-275)

    # --- GO HOME (only if running M07 by itself) ---
    # left_attachment.run_angle(400, -210)          # arm back to where it started
    # drive_base.straight(-300)                     # back into RIGHT base


def m08():  # Tangled
    # Starts: where M05 ends.   Ends: same row, a little right (M09 starts here).
    drive_base.turn(90)  # turn RIGHT
    drive_base.straight(M08_SLIDE_RIGHT)  # line up with the tree
    drive_base.turn(-90)  # turn LEFT to face up
    drive_base.straight(M08_DRIVE_UP)  # drive up to the tree
    left_attachment.run_angle(300, M08_ARM_PULL)  # pull the vine down
    drive_base.straight(-M08_DRAG)  # back up to pull it free
    left_attachment.run_angle(300, -M08_ARM_PULL)  # arm back up
    drive_base.straight(-(M08_DRIVE_UP - M08_DRAG))  # back to the row M05 ended on

    # --- GO HOME (only if stopping after M05 -> M08) ---
    # drive_base.straight(-(M05_DRIVE_UP + M05_PUSH - M05_BACK_OFF))  # back down
    # drive_base.turn(-90)                          # turn LEFT
    # drive_base.straight(M05_DRIVE_RIGHT + M08_SLIDE_RIGHT)          # into LEFT base


def m09():  # Research Platform
    # Starts: where M08 ends.   Ends: LEFT base.
    # NOTE: only lifts the platform so far. Camera trap and seed are not done yet.
    drive_base.turn(90)  # turn RIGHT
    drive_base.straight(M09_SLIDE_RIGHT)  # line up with the platform
    drive_base.turn(-90)  # turn LEFT to face up
    drive_base.straight(M09_DRIVE_UP)  # drive up to the platform
    left_attachment.run_angle(300, M09_ARM_LIFT)  # lift the platform
    left_attachment.run_angle(300, -M09_ARM_LIFT)  # arm back down

    # Drive home. These distances are worked out from the numbers above,
    # so they fix themselves if you change M05, M08 or M09.
    how_far_down = M09_DRIVE_UP + M05_DRIVE_UP + M05_PUSH - M05_BACK_OFF
    how_far_left = M05_DRIVE_RIGHT + M08_SLIDE_RIGHT + M09_SLIDE_RIGHT
    drive_base.straight(-how_far_down)  # back down to the bottom row
    drive_base.turn(-90)  # turn LEFT
    drive_base.straight(how_far_left)  # drive into the LEFT base


def m10():  # Fragile Microhabitats
    # No moves! We get these points by NOT bumping the spider and snail homes.
    pass


def m11():  # Window to the Past (teammates' mission) -- used in Run 4
    # Starts: where M07 ends.   Ends: near the RIGHT base.
    # NEW (Dec 2026): from M7_M11.txt.
    # NOTE: the arm ends +110 degrees from where M07 started it.
    left_attachment.run_angle(400, 450)
    drive_base.turn(-45)
    drive_base.straight(100)
    left_attachment.run_angle(400, -200)
    drive_base.straight(-340)
    left_attachment.run_angle(400, -350)


def m11_old_bump():  # Window to the Past, OLD bump route -- not in a run now
    # Was Run 8 before Dec 2026. Kept as a backup.
    # Starts: LEFT base.   Ends: near the root cover (around H4).
    drive_base.settings(150, 400, 60, 250)  # slower, careful speeds
    drive_base.straight(M11_DRIVE_OUT)  # out along the bottom row
    drive_base.turn(-90)  # turn LEFT to face up
    drive_base.straight(590)
    drive_base.turn(90)  # turn RIGHT
    drive_base.straight(440)
    drive_base.turn(-45)  # turn LEFT, toward the root cover
    drive_base.drive(M11_RAM_SPEED, 0)  # bump the root cover
    wait(M11_RAM_TIME)
    drive_base.brake()
    drive_base.straight(-M11_BACK_OFF)  # back away

    # --- GO HOME to the RIGHT base (rough guess, not tested) ---
    # drive_base.turn(135)                          # turn RIGHT to face down the field
    # drive_base.straight(600)                      # drive down into RIGHT base


def m12():  # Forest Elder, RING version (teammates' mission) -- used in Run 8
    # NEW (Dec 2026): from M12_Ring.txt. Runs by itself, not after M07.
    # Starts: a base (probably RIGHT -- confirm!).   Ends: on the field.
    # NOTE: the arm ends +40 degrees from where it started.
    drive_base.straight(275)
    drive_base.turn(25)
    left_attachment.run_angle(400, 440)
    drive_base.straight(85)
    drive_base.turn(55)
    drive_base.straight(-150)
    left_attachment.run_angle(400, -400)
    drive_base.turn(45)
    drive_base.straight(250)


def m12_old():  # Forest Elder, OLD version -- not in a run now
    # Was the end of Run 4 before Dec 2026. Kept as a backup.
    # Starts: where the OLD M07 ended.   Ends: near the tree (around J4).
    drive_base.turn(48)
    drive_base.straight(220)
    drive_base.turn(-50)
    drive_base.straight(-100)
    drive_base.turn(75)
    drive_base.turn(25)

    # --- GO HOME to the RIGHT base (rough guess, not tested) ---
    # drive_base.turn(82)                           # turn RIGHT to face down the field
    # drive_base.straight(300)                      # drive down into RIGHT base


def m13():  # Keystone Species
    # Starts: RIGHT base.   Ends: RIGHT base.
    drive_base.straight(M13_DRIVE_UP)  # drive up the right side
    drive_base.turn(90)  # turn RIGHT to face the wall
    drive_base.straight(M13_DRIVE_RIGHT)  # drive up to the platform
    left_attachment.run_angle(200, M13_ARM_DROP)  # set the species down, slowly
    drive_base.straight(-M13_DRIVE_RIGHT)  # back away, leaving it there
    left_attachment.run_angle(400, -M13_ARM_DROP)  # arm back up
    drive_base.turn(-90)  # turn LEFT to face up
    drive_base.straight(-M13_DRIVE_UP)  # back up into base


def m14():  # Seeds of Renewal
    # Starts: RIGHT base.   Ends: RIGHT base.
    # Load the seeds into the arm before starting!
    drive_base.turn(-90)  # turn LEFT
    drive_base.straight(M14_DRIVE_LEFT)  # drive to the station
    left_attachment.run_angle(200, M14_ARM_TIP)  # tip the seeds in, slowly
    wait(500)  # let them settle
    left_attachment.run_angle(400, -M14_ARM_TIP)  # arm back up
    drive_base.straight(-M14_DRIVE_LEFT)  # back into base
    drive_base.turn(90)  # turn RIGHT, back to the start direction


def m15():  # Biocentric Architecture (teammates' mission)
    # Starts: where M01 ends.   Ends: near the building (M06 starts here).
    # NEW (Dec 2026): from M1_M15(front)_M6.txt. Arm is now +385 / -385.
    drive_base.straight(-180)
    drive_base.turn(-90)
    drive_base.straight(430)
    left_attachment.run_angle(400, 385)  # NEW: was 320
    drive_base.turn(90)
    drive_base.straight(140)
    drive_base.straight(-200)
    left_attachment.run_angle(400, -385)  # NEW: was -310

    # --- GO HOME (only if stopping after M01 -> M15) ---
    # drive_base.turn(90)                          # turn RIGHT to face down
    # drive_base.straight(430)                      # drive down to the bottom row
    # drive_base.turn(90)                           # turn RIGHT to face left
    # drive_base.straight(460)                      # drive into LEFT base


def m15_backside():  # Biocentric Architecture, BACK SIDE (teammates') -- Run 9
    # NEW (Dec 2026): from "M15_backside 2.txt". Runs by itself.
    # Starts: a base (probably LEFT -- confirm!).   Ends: back near base.
    # Does the same mission as m15() in Run 3. Use only ONE of them.
    # NOTE: the arm ends +100 degrees from where it started.
    drive_base.turn(-47)
    left_attachment.run_angle(400, 350)
    drive_base.straight(475)
    drive_base.turn(-45)
    drive_base.straight(65)
    left_attachment.run_angle(400, 750)
    drive_base.straight(-25)
    drive_base.turn(25)
    drive_base.straight(5)
    left_attachment.run_angle(1600, -1000)  # fast!
    drive_base.straight(-550)


# =============================================================================
#  SECTION 6: RUNS
#  A run is one trip out from base. Each run does its missions in order.
# =============================================================================

def run_1():  # LEFT base: Exploding Seeds, then Flip the Rock
    m02()
    m03()


def run_2():  # LEFT base: Lucky Leaves
    m04()


def run_3():  # LEFT base: Drone, then Building, then Leafcutters
    # NEW (Dec 2026): from M1_M15(front)_M6.txt
    teammate_speeds()
    m01()
    m15()
    m06()


def run_4():  # RIGHT base: Fungus, then Window to the Past
    # NEW (Dec 2026): from M7_M11.txt (was M07 -> M12)
    teammate_speeds()
    m07()
    m11()


def run_5():  # RIGHT base: Keystone Species
    m13()


def run_6():  # LEFT base: Roots, then Tangled, then Research Platform
    m05()
    m08()
    m09()


def run_7():  # RIGHT base: Seeds of Renewal
    m14()


def run_8():  # RIGHT base (confirm!): Forest Elder, ring version
    # NEW (Dec 2026): from M12_Ring.txt (was the old M11 bump route)
    teammate_speeds()
    m12()


def run_9():  # LEFT base (confirm!): Building, from the back side
    # NEW (Dec 2026): from "M15_backside 2.txt"
    # Also does M15, like Run 3. Keep only one of them in RUNS.
    teammate_speeds()
    m15_backside()


# The order of the runs on the hub's screen.
# To skip a run, remove it from this list.
RUNS = [run_1, run_2, run_3, run_4, run_5, run_6, run_7, run_8, run_9]


# =============================================================================
#  SECTION 7: THE MENU
# =============================================================================

def start_run(run):
    """Get ready, do the run, then clean up."""
    team_speeds()
    drive_base.reset()  # start measuring from here
    hub.imu.reset_heading(0)  # the way the robot faces now = straight ahead
    run()
    stop_everything()
    team_speeds()
    happy_ending()


def main():
    current = 0
    hub.speaker.beep(600, 100)  # "I'm ready" beep
    wait_for_release()

    while True:
        hub.display.number(current + 1)  # show the run number

        # Wait for a button press
        pressed = ()
        while not pressed:
            pressed = hub.buttons.pressed()
            wait(10)
        wait_for_release()

        if Button.RIGHT in pressed:  # next run
            current = (current + 1) % len(RUNS)
            hub.speaker.beep(600, 60)
        elif Button.LEFT in pressed:  # previous run
            current = (current - 1) % len(RUNS)
            hub.speaker.beep(500, 60)
        elif Button.CENTER in pressed:  # GO!
            hub.speaker.beep(800, 100)
            start_run(RUNS[current])
            current = (current + 1) % len(RUNS)


main()