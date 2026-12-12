# =============================================================================
#   BIOGLOW ROBOT PROGRAM  --  FIRST LEGO League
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
# =============================================================================

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait
from umath import tan, pi

# =============================================================================
#  WHICH ROBOT?  Change ONLY this line:  "MAIN" or "SUPER"
# =============================================================================
ROBOT = "MAIN"

hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)       # Bluetooth button = STOP
hub.display.char("M" if ROBOT == "MAIN" else "S")  # shows which robot this file is for
wait(1000)


if ROBOT == "MAIN":
    left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
    right_drive = Motor(Port.B, Direction.CLOCKWISE)
    left_attachment = Motor(Port.C, Direction.CLOCKWISE)
    right_attachment = Motor(Port.D, Direction.CLOCKWISE)
    drive_base = DriveBase(left_drive, right_drive, wheel_diameter=56, axle_track=129)
    SIDE_DIFF = 0       # main robot is the reference, no turn correction
    FWD_DIFF = 0
    FORK_DROP = 0       # main robot's fork is already at the tuned height
else:  # ---- SUPER ROBOT settings below ----
    left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
    right_drive = Motor(Port.C, Direction.CLOCKWISE)
    right_attachment = Motor(Port.B, Direction.CLOCKWISE)
    left_attachment = right_attachment  # Super has one arm; both names use it
    drive_base = DriveBase(left_drive, right_drive, wheel_diameter=62.2, axle_track=128)
    SIDE_DIFF = 15 - 12   # main axle 15 right of center, Super's 12
    FWD_DIFF = 0          # TODO: main forward distance minus Super's
    FORK_DROP = 2 * 5.7   # Super's fork starts 2 mm higher (5.7 degrees per mm)

FORK_DOWN = 1   # flip to -1 if Super's fork goes up instead of down
drive_base.use_gyro(True)
DEFAULTS = drive_base.settings()

A = 1           # M03+M02, M07+M11+M12, M08+M04+M12 cane
B = 56 / 43     # M01+M15 front+M06, M15 back, M13 (tuned with 43 mm settings)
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


def straight(mm): # from `super_bot_run_test_6_1.py`
    drive_base.straight(mm * scale)


def turn(deg): # from `super_bot_run_test_6_1.py`
    half = max(-75, min(75, deg / 2)) * pi / 180
    before = -FWD_DIFF - SIDE_DIFF * tan(half)
    after = FWD_DIFF - SIDE_DIFF * tan(half)
    if abs(before) >= 1:
        drive_base.straight(before)
    drive_base.turn(deg)
    if abs(after) >= 1:
        drive_base.straight(after)


def fork_start():       # lowers Super's fork 2 mm; from `super_bot_run_test_6_1.py`
    if FORK_DROP:
        right_attachment.run_angle(400, FORK_DROP * FORK_DOWN)


def reset_drive_settings(sp=150, sa=563, tr=125, ta=565):
    drive_base.settings(straight_speed=sp * scale, straight_acceleration=sa * scale, turn_rate=tr, turn_acceleration=ta)


def set_drive_speed(ds=150):
    drive_base.settings(straight_speed=ds * scale)

# =============================================================================
#  MISSIONS
# =============================================================================
def m1_m15front_m6():  # Drone Survey, Biocentric Architecture (front), Leafcutter Frenzy
    # Starts: LEFT base.   Ends: right side of the field.
    reset_drive_settings()
    set_drive_speed(200)
    straight(700)
    straight(-180)
    turn(-90)
    straight(430)
    left_attachment.run_angle(speed=400, rotation_angle=420)
    turn(90)
    straight(140)
    straight(-200)
    left_attachment.run_angle(speed=400, rotation_angle=-385)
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
    turn(40)
    straight(50)

def m02():  # Exploding Seeds
    turn (54)
    #set_drive_speed(450)
    straight(555)
    right_attachment.run_angle(speed=800, rotation_angle=-230)
    straight(-26)
    right_attachment.run_angle(speed=400, rotation_angle=-172)
    #set_drive_speed(450)
    straight(-500)


def m03():  # Flip the Rock
    reset_drive_settings()
    fork_start()
    right_attachment.run_angle(speed=800, rotation_angle=-70)
    set_drive_speed(250)
    straight(355)
    set_drive_speed(450)
    straight(-355)


def m07_m11_m12():
    reset_drive_settings()                                    # from `super_bot_run_test_6_1.py`
    fork_start()                                              # from `super_bot_run_test_6_1.py`
    #left_attachment.run_angle(speed=400, rotation_angle=370)
    right_attachment.run_angle(speed=800, rotation_angle=370) # from `super_bot_run_test_6_1.py`
    #set_drive_speed(300)
    set_drive_speed(400)                                      # from `super_bot_run_test_6_1.py`
    straight(750)
    #left_attachment.run_angle(speed=400, rotation_angle=-160)
    right_attachment.run_angle(speed=400, rotation_angle=-150) # from `super_bot_run_test_6_1.py`
    straight(-60)
    straight(65)
    right_attachment.run_angle(speed=800, rotation_angle=150) # from `super_bot_run_test_6_1.py`
    straight(-357)
    #left_attachment.run_angle(speed=400, rotation_angle=500)
    right_attachment.run_angle(speed=400, rotation_angle=360) # from `super_bot_run_test_6_1.py`
    turn(-50)
    straight(100)
    #left_attachment.run_angle(speed=400, rotation_angle=-200)
    right_attachment.run_angle(speed=400, rotation_angle=-200) # from `super_bot_run_test_6_1.py`
    set_drive_speed(450)
    straight(-160)
    turn(86)
    #left_attachment.run_angle(speed=400, rotation_angle=-100)
    right_attachment.run_angle(speed=400, rotation_angle=-100) # from `super_bot_run_test_6_1.py`
    straight(160)
    turn(50)
    straight(-130)
    #left_attachment.run_angle(speed=400, rotation_angle=-300)
    right_attachment.run_angle(speed=400, rotation_angle=-300) # from `super_bot_run_test_6_1.py`
    straight(-30)
    turn(70)
    set_drive_speed(550)
    straight(350)


def m08_m04_m12cane():
    reset_drive_settings()
    fork_start()
    set_drive_speed(400)
    #straight(760)
    straight(750)           # from `super_bot_run_test_6_1.py`
    turn (90)
    set_drive_speed(300)
    straight(150)
    right_attachment.run_angle(speed=2000, rotation_angle=100)
    right_attachment.run_angle(speed=1000, rotation_angle=-90)
    #set_drive_speed(300)
    #straight(-80)
    straight(-70)           # from `super_bot_run_test_6_1.py`
    #turn(90)
    turn(180)               # from `super_bot_run_test_6_1.py`
    #straight (30)
    #turn(90)
    set_drive_speed(500)
    #straight(960)
    straight(959.4)         # from `super_bot_run_test_6_1.py`
    #turn(-20)
    turn(-25)               # from `super_bot_run_test_6_1.py`
    #straight(140)
    straight(158.5)         # from `super_bot_run_test_6_1.py`
    #turn(106)
    turn(112)               # from `super_bot_run_test_6_1.py`
    right_attachment.run_angle(speed=1000, rotation_angle=55)
    straight(80)
    right_attachment.run_angle(speed=2000, rotation_angle=120)
    straight(-20)
    right_attachment.run_angle(speed=2000, rotation_angle=-110)
    straight(-140)
    turn (-90)
    #straight(340)
    straight(350)           # from `super_bot_run_test_6_1.py`
    turn (66)
    set_drive_speed(200) 
    straight(235)
    right_attachment.run_angle(speed=2000, rotation_angle=100)
    straight(-100)
    #turn(40)
    turn(30)                # from `super_bot_run_test_6_1.py`
    set_drive_speed(500)
    straight(-660)


def m13():  # Keystone Species
    # Starts: RIGHT base.   Ends: RIGHT base.
    straight(580)
    turn(40)
    straight(70)
    right_attachment.run_angle(speed=400, rotation_angle=100)
    straight(-70)
    turn(140)
    straight(580)


def m15_back():  # Biocentric Architecture, BACK SIDE (teammates')
    # Starts: the RIGHT base.   Ends: back near base.
    turn(-47)
    left_attachment.run_angle(speed=400, rotation_angle=350)
    set_drive_speed(250)    # from `super_bot_run_test_6_1.py`
    straight(465)
    turn(-45)
    straight(90)            # was 70; latest update 12/12/26 13:22
    left_attachment.run_angle(speed=400, rotation_angle=750)
    straight(-30)           # was -20; latest update 12/12/26 13:22
    turn(25)
    straight(5)
    left_attachment.run_angle(speed=1600, rotation_angle=-1000)
    set_drive_speed(450)    # from `super_bot_run_test_6_1.py`
    straight(-550)


# =============================================================================
#  RUNS - these can be changed around as needed
# =============================================================================

def run_1(): # M3 Flip the Rock, M2 Exploding Seeds
    m03()
    m02()


def run_2(): # M1 Drone Survey, M15 Biocentric, M6 Leafcutter
    m1_m15front_m6()


def run_3(): # M15 Biocentric Architecture
    m15_back()


def run_4(): # M7 Fungus, M11 Window, M12 Forest Elder, ring (forklift)
    m07_m11_m12()


def run_5(): # M13 Keystone Species
    m13()


def run_6(): # M8, M4, M12 cane (forklift)
    m08_m04_m12cane()


RUNS = [(run_1, A), (run_2, B), (run_3, B), (run_4, A), (run_5, B), (run_6, A)] # from `super_bot_run_test_6_1.py`

# =============================================================================
#  THE MENU
# =============================================================================

def start_run(number):
    global scale                    # from `super_bot_run_test_6_1.py`
    run, scale = RUNS[number]       # from `super_bot_run_test_6_1.py`
    drive_base.settings(*DEFAULTS)  # from `super_bot_run_test_6_1.py`
    drive_base.reset()              # from `super_bot_run_test_6_1.py`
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
            wait(300)           # from `super_bot_run_test_6_1.py`
            #start_run(RUNS[current])
            start_run(current)  # from `super_bot_run_test_6_1.py`
            current = (current + 1) % len(RUNS)


main()
