from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# SUPER ROBOT - FLL (Pybricks)  - same runs as the main robot
# Middle button = GO. Left/Right = pick run. Bluetooth button = STOP.
# After each run it shows the next number, so just go 1 to 6 in order.
# 1 M3+M2 | 2 M1+M15+M6 | 3 M15 back | 4 M7+M11+M12 | 5 M13 | 6 M8+M4+M12 cane

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait
from umath import tan, pi

hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)

left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.C, Direction.CLOCKWISE)
right_attachment = Motor(Port.B, Direction.CLOCKWISE)  # the only arm

# ---- SUPER'S BODY (all in mm) ----
WHEEL = 62.2       # tire size. Tune with the 1-meter test.
TRACK = 128      # center of left tire to center of right tire
# Tool axle offset vs the main robot (main minus Super).
SIDE_DIFF = 15 - 12   # main axle 15 right of center, Super's 12
FWD_DIFF = 0          # TODO: main forward distance minus Super's
# Forklift: 500 degrees = about 87.7 mm of lift = 5.7 degrees per mm.
# Super's fork starts 2 mm higher, so it drops 2 mm at the start of
# forklift runs. Flip FORK_DOWN to 1 if it goes up instead.
FORK_DROP = 2 * 5.7
FORK_DOWN = 1

drive_base = DriveBase(left_drive, right_drive, wheel_diameter=WHEEL, axle_track=TRACK)
drive_base.use_gyro(True)
DEFAULTS = drive_base.settings()

A = 1          # runs 1, 4, 6
B = 56 / 43    # runs 2, 3, 5 (tuned with 43 mm settings)
scale = 1


def straight(mm):
    drive_base.straight(mm * scale)


def turn(deg):
    # Turn so the TOOL axle ends up where the main robot's tool would be.
    half = max(-75, min(75, deg / 2)) * pi / 180
    before = -FWD_DIFF - SIDE_DIFF * tan(half)
    after = FWD_DIFF - SIDE_DIFF * tan(half)
    if abs(before) >= 1:
        drive_base.straight(before)
    drive_base.turn(deg)
    if abs(after) >= 1:
        drive_base.straight(after)


def fork_start():
    right_attachment.run_angle(400, FORK_DROP * FORK_DOWN)


def reset_drive_settings():
    drive_base.settings(straight_speed=150 * scale, straight_acceleration=563 * scale,
                        turn_rate=125, turn_acceleration=565)


def set_drive_speed(ds=150):
    drive_base.settings(straight_speed=ds * scale)


def run_1():  # M3 Flip the Rock, M2 Exploding Seeds   (forklift)
    reset_drive_settings()
    fork_start()
    right_attachment.run_angle(speed=800, rotation_angle=-70)
    set_drive_speed(250)
    straight(355)
    set_drive_speed(450)
    straight(-355)
    turn(54)
    straight(555)
    right_attachment.run_angle(speed=800, rotation_angle=-230)
    straight(-26)
    right_attachment.run_angle(speed=400, rotation_angle=-172)
    straight(-500)


def run_2():  # M1 Drone Survey, M15 Biocentric, M6 Leafcutter
    reset_drive_settings()
    set_drive_speed(250)
    straight(700)
    straight(700)   # CHECK: two 700s in a row
    straight(-180)
    turn(-90)
    straight(430)
    right_attachment.run_angle(speed=400, rotation_angle=420)
    turn(90)
    straight(140)
    straight(-200)
    right_attachment.run_angle(speed=400, rotation_angle=-385)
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
    turn(45)


def run_3():  # M15 Biocentric Architecture
    turn(-47)
    right_attachment.run_angle(speed=400, rotation_angle=350)
    set_drive_speed(250)
    straight(465)
    turn(-45)
    straight(70)
    right_attachment.run_angle(speed=400, rotation_angle=750)
    straight(-20)
    turn(25)
    straight(5)
    right_attachment.run_angle(speed=1600, rotation_angle=-1000)
    set_drive_speed(450)
    straight(-550)


def run_4():  # M7 Fungus, M11 Window, M12 Forest Elder, ring   (forklift)
    reset_drive_settings()
    fork_start()
    right_attachment.run_angle(speed=800, rotation_angle=370)
    set_drive_speed(400)
    straight(750)
    right_attachment.run_angle(speed=400, rotation_angle=-150)
    straight(-60)
    straight(65)
    right_attachment.run_angle(speed=800, rotation_angle=150)
    straight(-357)
    right_attachment.run_angle(speed=400, rotation_angle=360)
    turn(-50)
    straight(100)
    right_attachment.run_angle(speed=400, rotation_angle=-200)
    set_drive_speed(450)
    straight(-160)
    turn(86)
    right_attachment.run_angle(speed=400, rotation_angle=-100)
    straight(160)
    turn(50)
    straight(-130)
    right_attachment.run_angle(speed=400, rotation_angle=-300)
    straight(-30)
    turn(70)
    set_drive_speed(550)
    straight(350)


def run_5():  # M13 Keystone Species
    straight(580)
    turn(40)
    straight(70)
    right_attachment.run_angle(400, 100)
    straight(-70)
    turn(140)
    straight(580)


def run_6():  # M8, M4, M12 cane   (forklift)
    reset_drive_settings()
    fork_start()
    set_drive_speed(400)
    straight(750)
    turn(90)
    set_drive_speed(300)
    straight(150)
    right_attachment.run_angle(speed=2000, rotation_angle=100)
    right_attachment.run_angle(speed=1000, rotation_angle=-90)
    straight(-70)
    turn(180)
    set_drive_speed(500)
    straight(959.4)
    turn(-25)
    straight(158.5)
    turn(112)
    right_attachment.run_angle(speed=1000, rotation_angle=55)
    straight(80)
    right_attachment.run_angle(speed=2000, rotation_angle=120)
    straight(-20)
    right_attachment.run_angle(speed=2000, rotation_angle=-110)
    straight(-140)
    turn(-90)
    straight(350)
    turn(66)
    set_drive_speed(200)
    straight(235)
    right_attachment.run_angle(speed=2000, rotation_angle=100)
    straight(-100)
    turn(30)
    set_drive_speed(500)
    straight(-660)


RUNS = [(run_1, A), (run_2, B), (run_3, B), (run_4, A), (run_5, B), (run_6, A)]


def start_run(number):
    global scale
    run, scale = RUNS[number]
    drive_base.settings(*DEFAULTS)
    drive_base.reset()
    hub.imu.reset_heading(0)
    run()
    drive_base.stop()
    right_attachment.stop()
    hub.speaker.beep(1000, 150)
    hub.display.icon(Icon.HAPPY)
    wait(800)


def wait_for_release():
    while hub.buttons.pressed():
        wait(10)


def main():
    current = 0
    hub.speaker.beep(600, 100)
    wait_for_release()
    while True:
        hub.display.number(current + 1)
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
        elif Button.CENTER in pressed:
            hub.speaker.beep(800, 100)
            wait(300)
            start_run(current)
            current = (current + 1) % len(RUNS)


main()