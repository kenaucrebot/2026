# =============================================================================
#   BIOGLOW ROBOT PROGRAM  --  FIRST LEGO League
#   *** MAIN ROBOT ONLY ***  (for the Super robot, use main-robot-changeable.py)
#
#   HOW TO DRIVE THE ROBOT
#     1. Press the middle button to start the program (beep, then the number 1).
#     2. Press LEFT or RIGHT to pick the run number.
#     3. Put the robot in its starting spot (see the list below).
#     4. Press the MIDDLE button. The robot goes!
#     5. When it is done, it beeps and shows a happy face.
#     To STOP everything: press the BLUETOOTH button.
#
#   THE RUNS
#   +-----+-------------+---------------------------------------------+--------------------+
#   | Run | Start spot  | Missions                                    | Ends               |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   1 | LEFT base   | M03 Flip the Rock                           | LEFT side          |
#   |     |             | M02 Exploding Seeds                         |                    |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   2 | LEFT base   | M01 Drone Survey                            | Right side of the  |
#   |     |             | M15 Biocentric Architecture (front)         | field              |
#   |     |             | M06 Leafcutter Frenzy                       |                    |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   3 | RIGHT base  | M15 Biocentric Architecture (back side)     | Back near base     |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   4 | RIGHT base  | M07 Humongous Fungus                        | ?                  |
#   |     |             | M11 Window to the Past                      |                    |
#   |     |             | M12 Forest Elder (ring)                     |                    |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   5 | RIGHT base  | M13 Keystone Species                        | RIGHT base         |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   6 | RIGHT base  | M08 Tangled                                 | ?                  |
#   |     |             | M04 Lucky Leaves                            |                    |
#   |     |             | M12 Forest Elder (cane)                     |                    |
#   +-----+-------------+---------------------------------------------+--------------------+
#
#   WHICH ARM EACH RUN USES  (main robot: LEFT arm = Port C, RIGHT arm = Port D)
#   +-------------------------------+-----------+--------------------------------------+
#   | Missions                      | Arm       | Where the value came from            |
#   +-------------------------------+-----------+--------------------------------------+
#   | M03 + M02                     | RIGHT (D) | Tuned on SUPER (its one arm), and    |
#   |                               |           | the main robot's M2_M3.py also used  |
#   |                               |           | the right arm.                       |
#   | M01 + M15 front + M06         | LEFT  (C) | Main robot's own file.               |
#   | M15 back                      | LEFT  (C) | Main robot's own file.               |
#   | M07 + M11 + M12 ring          | RIGHT (D) | ** NOT SURE **  Daniel's Super code  |
#   |                               |   ???     | uses Super's one arm. The older main |
#   |                               |           | robot code used the LEFT arm (C).    |
#   | M13                           | RIGHT (D) | Main robot's own file.               |
#   | M08 + M04 + M12 cane          | RIGHT (D) | Main robot's own file.               |
#   +-------------------------------+-----------+--------------------------------------+
#   To switch a run to the other arm, change ONE line: the "arm = ..." line at the
#   top of that run's function below.
#
# =============================================================================

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# =============================================================================
#  ROBOT PARTS SETUP  (MAIN ROBOT)
# =============================================================================
hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)  # Bluetooth button = STOP
hub.display.char("M")                         # "M" = main robot program
wait(1000)

left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)   # left wheel
right_drive = Motor(Port.B, Direction.CLOCKWISE)         # right wheel
left_attachment = Motor(Port.C, Direction.CLOCKWISE)     # LEFT arm
right_attachment = Motor(Port.D, Direction.CLOCKWISE)    # RIGHT arm
drive_base = DriveBase(left_drive, right_drive, 43, 114)  # the setting most missions were built on
drive_base.use_gyro(True)
DEFAULTS = drive_base.settings()

# Most missions were tuned with the 43 mm setting above, so their numbers are used as-is.
# The M03+M02, M07+M11+M12 and M08+M04+M12 cane runs were tuned with 56 mm settings
# (M03+M02 on the Super robot), so their distances and speeds are multiplied by 43/56
# to drive the same real distance on this setting.
TUNED_43 = 1         # M01+M15 front+M06, M15 back, M13
TUNED_56 = 43 / 56   # M03+M02, M07+M11+M12, M08+M04+M12 cane
scale = 1


# =============================================================================
#  HELPERS
# =============================================================================

def stop_everything():
    drive_base.stop()
    left_attachment.stop()
    right_attachment.stop()


def wait_for_release():
    while hub.buttons.pressed():
        wait(10)


def happy_ending():
    hub.speaker.beep(800, 100)
    hub.display.icon(Icon.HAPPY)
    wait(1000)


def straight(mm):
    drive_base.straight(mm * scale)


def turn(deg):
    drive_base.turn(deg)


def reset_drive_settings(sp=150, sa=563, tr=125, ta=565):
    drive_base.settings(straight_speed=sp * scale, straight_acceleration=sa * scale, turn_rate=tr, turn_acceleration=ta)


def set_drive_speed(ds=150):
    drive_base.settings(straight_speed=ds * scale)


# =============================================================================
#  MISSIONS  (one function per run)
# =============================================================================

def m03_m02():  # Flip the Rock, Exploding Seeds
    # Starts: LEFT base.   Ends: LEFT side.
    # Tuned on the SUPER robot (63 mm setting, close to Super's real 62.2 mm wheels).
    # ARM: RIGHT arm (Port D). Super has one arm; the main robot's M2_M3.py used the right arm too.
    arm = right_attachment
    reset_drive_settings()
    # --- M03 Flip the Rock ---
    arm.run_angle(speed=800, rotation_angle=-70)
    set_drive_speed(250)
    straight(355)
    set_drive_speed(450)
    straight(-355)
    # --- M02 Exploding Seeds ---
    turn(54)
    straight(555)
    arm.run_angle(speed=800, rotation_angle=-230)
    straight(-26)
    arm.run_angle(speed=400, rotation_angle=-172)
    straight(-500)


def m1_m15front_m6():  # Drone Survey, Biocentric Architecture (front), Leafcutter Frenzy
    # Starts: LEFT base.   Ends: right side of the field.
    # ARM: LEFT arm (Port C), from the main robot's own file.
    arm = left_attachment
    reset_drive_settings()
    # --- M01 Drone Survey ---
    set_drive_speed(200)    # latest update 12/12/26 13:22, was 250
    straight(700)
    # --- M15 Biocentric Architecture (front) ---
    straight(-180)
    turn(-90)
    straight(430)
    arm.run_angle(speed=400, rotation_angle=420)
    turn(90)
    straight(140)
    straight(-200)
    arm.run_angle(speed=400, rotation_angle=-385)
    # --- M06 Leafcutter Frenzy ---
    turn(-45)
    straight(220)
    turn(45)
    straight(425)
    turn(-45)
    straight(300)
    straight(-100)
    turn(70)
    set_drive_speed(450)
    straight(300)
    turn(30)
    straight(350)
    set_drive_speed()
    turn(40)                # was 45; latest update 12/12/26 13:22
    straight(50)            # latest update 12/12/26 13:22


def m15_back():  # Biocentric Architecture, BACK SIDE
    # Starts: RIGHT base.   Ends: back near base.
    # ARM: LEFT arm (Port C), from the main robot's own file.
    arm = left_attachment
    turn(-47)
    arm.run_angle(speed=400, rotation_angle=350)
    set_drive_speed(250)
    straight(465)
    turn(-45)
    straight(90)            # was 70; latest update 12/12/26 13:22
    arm.run_angle(speed=400, rotation_angle=750)
    straight(-30)           # was -20; latest update 12/12/26 13:22
    turn(25)
    straight(5)
    arm.run_angle(speed=1600, rotation_angle=-1000)
    set_drive_speed(450)
    straight(-550)


def m07_m11_m12():  # Humongous Fungus, Window to the Past, Forest Elder (ring)
    # Starts: RIGHT base.
    # Numbers are from Daniel's super_bot_run_test_6_1.py.
    # ARM: ** NOT SURE **  Set to the RIGHT arm (Port D) to match Daniel's code.
    #      Daniel's code was written for Super, which has only one arm. The older
    #      main robot code did this run with the LEFT arm (Port C).
    #      If this run uses the LEFT arm on the main robot, change the next line to:
    #          arm = left_attachment
    arm = right_attachment
    reset_drive_settings()
    # --- M07 Humongous Fungus ---
    arm.run_angle(speed=800, rotation_angle=370)
    set_drive_speed(400)
    straight(750)
    arm.run_angle(speed=400, rotation_angle=-150)
    straight(-60)
    straight(65)
    arm.run_angle(speed=800, rotation_angle=150)
    straight(-357)
    # --- M11 Window to the Past ---
    arm.run_angle(speed=400, rotation_angle=360)
    turn(-50)
    straight(100)
    arm.run_angle(speed=400, rotation_angle=-200)
    # --- M12 Forest Elder (ring) ---
    set_drive_speed(450)
    straight(-160)
    turn(86)
    arm.run_angle(speed=400, rotation_angle=-100)
    straight(160)
    turn(50)
    straight(-130)
    arm.run_angle(speed=400, rotation_angle=-300)
    straight(-30)
    # --- return home ---
    turn(70)
    set_drive_speed(550)
    straight(350)


def m13():  # Keystone Species
    # Starts: RIGHT base.   Ends: RIGHT base.
    # ARM: RIGHT arm (Port D), from the main robot's own file.
    arm = right_attachment
    straight(580)
    turn(40)
    straight(70)
    arm.run_angle(speed=400, rotation_angle=100)   # drop the keystone species
    straight(-70)
    turn(140)
    straight(580)


def m08_m04_m12cane():  # Tangled, Lucky Leaves, Forest Elder (cane)
    # Starts: RIGHT base.
    # Numbers are from Daniel's super_bot_run_test_6_1.py (his clean-up of the main robot's file).
    # ARM: RIGHT arm (Port D), from the main robot's own file.
    arm = right_attachment
    reset_drive_settings()
    # --- M08 Tangled ---
    set_drive_speed(400)
    straight(750)
    turn(90)
    set_drive_speed(300)
    straight(150)
    arm.run_angle(speed=2000, rotation_angle=100)
    arm.run_angle(speed=1000, rotation_angle=-90)
    # --- M04 Lucky Leaves ---
    straight(-70)
    turn(180)
    set_drive_speed(500)
    straight(959.4)
    turn(-25)
    straight(158.5)
    turn(112)
    arm.run_angle(speed=1000, rotation_angle=55)
    straight(80)
    arm.run_angle(speed=2000, rotation_angle=120)
    straight(-20)
    arm.run_angle(speed=2000, rotation_angle=-110)
    straight(-140)
    # --- M12 Forest Elder (cane) ---
    turn(-90)
    straight(350)
    turn(66)
    set_drive_speed(200)
    straight(235)
    arm.run_angle(speed=2000, rotation_angle=100)
    straight(-100)
    # --- return home ---
    turn(30)
    set_drive_speed(500)
    straight(-660)


# =============================================================================
#  RUNS - these can be changed around as needed
# =============================================================================

def run_1():  # M03 Flip the Rock, M02 Exploding Seeds
    m03_m02()


def run_2():  # M01 Drone Survey, M15 Biocentric (front), M06 Leafcutter
    m1_m15front_m6()


def run_3():  # M15 Biocentric Architecture (back side)
    m15_back()


def run_4():  # M07 Fungus, M11 Window, M12 Forest Elder (ring)
    m07_m11_m12()


def run_5():  # M13 Keystone Species
    m13()


def run_6():  # M08 Tangled, M04 Lucky Leaves, M12 Forest Elder (cane)
    m08_m04_m12cane()


RUNS = [
    (run_1, TUNED_56),  # M03 + M02
    (run_2, TUNED_43),  # M01 + M15 front + M06
    (run_3, TUNED_43),  # M15 back
    (run_4, TUNED_56),  # M07 + M11 + M12 ring
    (run_5, TUNED_43),  # M13
    (run_6, TUNED_56),  # M08 + M04 + M12 cane
]


# =============================================================================
#  THE MENU
# =============================================================================

def start_run(number):
    global scale
    run, scale = RUNS[number]
    drive_base.settings(*DEFAULTS)
    drive_base.reset()
    hub.imu.reset_heading(0)
    run()
    stop_everything()
    happy_ending()


def main():
    current = 0
    hub.speaker.beep(600, 100)
    wait_for_release()

    while True:
        hub.display.number(current + 1)  # show the run number

        # Wait for a button press
        pressed = ()
        while not pressed:
            pressed = hub.buttons.pressed()
            wait(10)
        wait_for_release()

        if Button.RIGHT in pressed:
            current = (current + 1) % len(RUNS)
            hub.speaker.beep(600, 60)
        elif Button.LEFT in pressed:
            current = (current - 1) % len(RUNS)
            hub.speaker.beep(500, 60)
        elif Button.CENTER in pressed:  # GO!
            hub.speaker.beep(800, 100)
            wait(300)
            start_run(current)
            current = (current + 1) % len(RUNS)


main()
