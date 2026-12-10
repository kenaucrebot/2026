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
#   |     |             | M12 Forest Elder                            |                    |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   5 | RIGHT base  | M13 Keystone Species                        | RIGHT base         |
#   +-----+-------------+---------------------------------------------+--------------------+
#   |   6 | ?           | M08 Tangled                                 | ?                  |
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

# =============================================================================
#  ROBOT PARTS SETUP
# =============================================================================
hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)  # Bluetooth button = STOP

left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, 43, 114) # main robot settings
drive_base.use_gyro(True)  # keeps the robot driving straight

left_attachment = Motor(Port.C, Direction.CLOCKWISE)  # left arm
right_attachment = Motor(Port.D, Direction.CLOCKWISE)  # right arm


# =============================================================================
#  HELPERS
# =============================================================================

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
#  MISSIONS
# =============================================================================

def m01():  # Drone Survey
    # Starts: LEFT base.   Ends: out on the bottom row (M15 starts here).
    reset_drive_settings()
    set_drive_speed(250)
    drive_base.straight(700)


def m02():  # Exploding Seeds
    def reset_drive_setting():
        drive_base.settings(straight_speed=250, straight_acceleration=563, turn_rate=125, turn_acceleration=565)

    def set_drive_speed(ds=250):
        drive_base.settings(straight_speed=ds)

    # actual mission
    drive_base = DriveBase(left_drive, right_drive, wheel_diameter=63, axle_track=125)  # was 56, 129
    drive_base.use_gyro(True)
    
    drive_base.turn (54) #drive_base.turn(55)
    set_drive_speed(450)
    drive_base.straight(555) #drive_base.straight(550)
    right_attachment.run_angle(800, -230)
    drive_base.straight(-26)
    right_attachment.run_angle(400, -172)
    set_drive_speed(450)
    drive_base.straight(-500) #drive_base.straight(-150)


def m03():  # Flip the Rock
    def reset_drive_setting():
        drive_base.settings(straight_speed=250, straight_acceleration=563, turn_rate=125, turn_acceleration=565)

    def set_drive_speed(ds=250):
        drive_base.settings(straight_speed=ds)

    # actual mission
    drive_base = DriveBase(left_drive, right_drive, wheel_diameter=63, axle_track=125)  # was 56, 129
    drive_base.use_gyro(True)
    
    right_attachment.run_angle(speed=800, rotation_angle=-70) #right_attachment.run_angle(800, -90)
    set_drive_speed(250)
    drive_base.straight(355)
    set_drive_speed(450)
    drive_base.straight(-355)


def m04():  # Lucky Leaves
    pass


def m05():  # Reaching Roots
    pass


def m06():  # Leafcutter Frenzy (teammates' mission)
    # Starts: where M15 ends.   Ends: right side of the field.
    # NEW (Dec 2026): from M1_M15(front)_M6.txt.
    reset_drive_settings()
    set_drive_speed(250)
    drive_base.turn(-45)
    drive_base.straight(220)
    drive_base.turn(45)
    drive_base.straight(425)
    drive_base.turn(-45)
    drive_base.straight(400)
    drive_base.straight(-100)
    drive_base.turn(70)
    drive_base.straight(300)
    drive_base.turn(30)
    drive_base.straight(350)
    drive_base.turn(45)


def m07():  # Humongous Fungus (teammates' mission)
    # Starts: RIGHT base.   Ends: 300 mm out from base (M11 starts here).
    # NEW (Dec 2026): from M7_M11.txt.
    reset_drive_settings()
    set_drive_speed(250)
    left_attachment.run_angle(400, 360)
    drive_base.straight(575)
    left_attachment.run_angle(400, -150)
    drive_base.straight(-75)
    drive_base.straight(75)
    drive_base.straight(-275)

def m07_m11_m12():
    drive_base = DriveBase(left_drive, right_drive, wheel_diameter=56, axle_track=129)
    drive_base.use_gyro(True)
    
    def reset_drive_settings():
        drive_base.settings(straight_speed=150, straight_acceleration=563, turn_rate=125, turn_acceleration=565)
    def set_drive_speed(ds=150):
        drive_base.settings(straight_speed=ds)
        
    reset_drive_settings()

    # actual missions
    left_attachment.run_angle(speed=400, rotation_angle=370)
    set_drive_speed(300)
    drive_base.straight(750)
    left_attachment.run_angle(speed=400, rotation_angle=-160)
    drive_base.straight(-60)
    drive_base.straight(65)
    drive_base.straight(-357)
    left_attachment.run_angle(speed=400, rotation_angle=500)
    drive_base.turn(-50)
    drive_base.straight(100)
    left_attachment.run_angle(speed=400, rotation_angle=-200)
    set_drive_speed(450)
    drive_base.straight(-160)
    drive_base.turn(86)
    left_attachment.run_angle(speed=400, rotation_angle=-100)
    drive_base.straight(160)
    drive_base.turn(50)
    drive_base.straight(-130)
    left_attachment.run_angle(speed=400, rotation_angle=-300)
    drive_base.straight(-30)
    drive_base.turn(70)
    set_drive_speed(500)
    drive_base.straight(350)


def m08_m04_m12cane():
    drive_base = DriveBase(left_drive, right_drive, wheel_diameter=56, axle_track=129)
    drive_base.use_gyro(True)
    
    def reset_drive_setting():
        drive_base.settings(straight_speed=200, straight_acceleration=563, turn_rate=125, turn_acceleration=565)

    def set_drive_speed(ds=250):
        drive_base.settings(straight_speed=ds)

    hub.speaker.beep()
    set_drive_speed(400)
    drive_base.straight(760)
    drive_base.turn (90) 
    set_drive_speed(300)
    drive_base.straight(150)
    right_attachment.run_angle(speed=2000, rotation_angle=100)
    right_attachment.run_angle(speed=1000, rotation_angle=-90)
    set_drive_speed(300)
    drive_base.straight(-80)
    drive_base.turn (90) 
    drive_base.straight (30)
    drive_base.turn (90) 
    set_drive_speed(500)
    drive_base.straight(960)
    drive_base.turn (-20) 
    drive_base.straight(140)
    drive_base.turn (106) 
    right_attachment.run_angle(speed=1000, rotation_angle=55)
    drive_base.straight(80)
    right_attachment.run_angle(speed=2000, rotation_angle=120)
    drive_base.straight(-20)
    right_attachment.run_angle(speed=2000, rotation_angle=-110)
    drive_base.straight(-140)
    drive_base.turn (-90) 
    drive_base.straight(340)
    drive_base.turn (66)
    set_drive_speed(200) 
    drive_base.straight(235)
    right_attachment.run_angle(speed=2000, rotation_angle=100)
    drive_base.straight(-100)
    drive_base.turn (40)
    set_drive_speed(500)
    drive_base.straight(-660)

def m09():  # Research Platform
    pass


def m10():  # Fragile Microhabitats
    pass


def m11():  # Window to the Past (teammates' mission)
    # Starts: where M07 ends.   Ends: near the RIGHT base.
    # NEW (Dec 2026): from M7_M11.txt.
    left_attachment.run_angle(400, 490)
    drive_base.turn(-45)
    drive_base.straight(100)
    left_attachment.run_angle(400, -200)
    drive_base.straight(-300)
    left_attachment.run_angle(400, -360)
    drive_base.turn(45)
    drive_base.straight(-150)


def m12_front():  # Forest Elder, RING version (teammates' mission)
    # NEW (Dec 2026): from M12_Ring.txt.
    # Starts: RIGHT base.   Ends: on the field.
    drive_base.straight(275)
    drive_base.turn(25)
    left_attachment.run_angle(400, 440)
    drive_base.straight(85)
    drive_base.turn(55)
    drive_base.straight(-150)
    left_attachment.run_angle(200, -400)
    drive_base.turn(45)
    drive_base.straight(250)
    drive_base.turn(50)
    drive_base.straight(90)


def m13():  # Keystone Species
    # Starts: RIGHT base.   Ends: RIGHT base.
    drive_base.straight(580)  # drive up the right side
    drive_base.turn(40)  # turn RIGHT toward the platform
    drive_base.straight(70)  # drive in to the platform
    right_attachment.run_angle(400, 100)  # drop the keystone species
    drive_base.straight(-70)  # back away, leaving it there
    drive_base.turn(140)  # turn around to face home
    drive_base.straight(580)  # drive forward back into base


def m14():  # Seeds of Renewal
    pass


def m15_front():  # Biocentric Architecture (teammates' mission)
    # Starts: where M01 ends.   Ends: near the building (M06 starts here).
    # NEW (Dec 2026): from M1_M15(front)_M6.txt.
    reset_drive_settings()
    set_drive_speed(250)
    drive_base.straight(-180)
    drive_base.turn(-90)
    drive_base.straight(430)
    left_attachment.run_angle(400, 420)
    drive_base.turn(90)
    drive_base.straight(140)
    drive_base.straight(-200)
    left_attachment.run_angle(400, -385)


def m15_back():  # Biocentric Architecture, BACK SIDE (teammates')
    # NEW (Dec 2026): from "M15_backside 2.txt".
    # Starts: the RIGHT base.   Ends: back near base.

drive_base.turn(-47)
left_attachment.run_angle(speed=400, rotation_angle=350)
set_drive_speed(250)
drive_base.straight(465)
drive_base.turn(-45)
drive_base.straight(70)
left_attachment.run_angle(speed=400, rotation_angle=750)
drive_base.straight(-20)
drive_base.turn(25)
drive_base.straight(5)
left_attachment.run_angle(speed=1600, rotation_angle=-1000)
set_drive_speed(450)
drive_base.straight(-550)


# =============================================================================
#  RUNS - these can be changed around as needed
# =============================================================================

def run_1():
    m03()
    m02()

def run_2():
    m01()
    m15_front()
    m06()

def run_3():
    m15_back()

def run_4():
    m07_m11_m12()
    #m07()
    #m11()

def run_5():
    m13()

def run_6():
    m08_m04_m12cane()


RUNS = [run_1, run_2, run_3, run_4, run_5, run_6]


# =============================================================================
#  THE MENU
# =============================================================================

def start_run(run):
    """Get ready, do the run, then clean up."""
    drive_base.reset()  # start measuring from here
    hub.imu.reset_heading(0)  # the way the robot faces now = straight ahead
    run()
    stop_everything()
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
