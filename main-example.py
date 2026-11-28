# This main-example.py needs to be edited with the actual mission functions. Each mission function is held within `mission_files/`
# and is an independent python program that can run on its own. Verify each mission works, verify how missions interact with eachother,
# and then add the finished mission functions into their respective spots. It is also important to include the mission-specific variables.
# Once missions are included, edit the run functions to account for what missions each run does. 
# =============================================================================
#  FIRST LEGO League — Mission Run Selector
#  Author: Coach Mark Smith-Guerrero, Kendall Painley, Ken Aucremanne
#
#  HOW TO START A RUN
#    1. Start this program (center button on the hub). The display shows 1.
#    2. Press LEFT or RIGHT to scroll to the run number you want.
#    3. Press CENTER to launch that run.
#    4. When the run ends, the menu moves on to the next run number.
#    To stop the program, press the BLUETOOTH button.
#
#  HOW TO CUSTOMIZE
#    - Change robot measurements and default speeds in SECTION 1.
#    - Write each mission in its own function, then call it from a run.
#    - Add, remove, or reorder runs in the run list in SECTION 5.
#    - See README.md for the full library reference and hints.
# =============================================================================

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Direction, Port, Stop, Icon, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

# --- Settings and Hardware Setup ---
WHEEL_DIAMETER = 43         # mm
AXLE_TRACK = 114            # mm — distance between where the wheels touch the mat

DEFAULT_STRAIGHT_SPEED = 150    # mm/s
DEFAULT_STRAIGHT_ACCEL = 563    # mm/s²
DEFAULT_TURN_RATE = 125         # deg/s
DEFAULT_TURN_ACCEL = 565        # deg/s²

LOOP_DELAY = 10             # ms between button checks

hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)  # Frees CENTER button to launch runs

left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, wheel_diameter=WHEEL_DIAMETER, axle_track=AXLE_TRACK)
drive_base.use_gyro(True)  # Built-in gyro heading stabilization
ORIGINAL_SETTINGS = drive_base.settings()  # Pybricks speeds the mission files were written with

left_attachment = Motor(Port.C, Direction.CLOCKWISE)
right_attachment = Motor(Port.D, Direction.CLOCKWISE)

# --- Helper Functions ---
def reset_drive_settings():
    """Put speeds back to the team defaults."""
    drive_base.settings(
        straight_speed=DEFAULT_STRAIGHT_SPEED,
        straight_acceleration=DEFAULT_STRAIGHT_ACCEL,
        turn_rate=DEFAULT_TURN_RATE,
        turn_acceleration=DEFAULT_TURN_ACCEL,
    )


def use_original_speeds():
    """Use the speeds the copied mission code was written with."""
    drive_base.stop()
    drive_base.settings(*ORIGINAL_SETTINGS)


def set_speed(straight=None, turn=None):
    """Change speed partway through a run. Example: set_speed(straight=400)"""
    drive_base.stop()           # settings can only change while stopped
    if straight is not None:
        drive_base.settings(straight_speed=straight)
    if turn is not None:
        drive_base.settings(turn_rate=turn)


def stop_all():
    """Stop the drive base and both attachment motors."""
    drive_base.stop()
    left_attachment.stop()
    right_attachment.stop()


def wait_for_release():
    """Wait until no buttons are held, so one press doesn't start two runs."""
    while hub.buttons.pressed():
        wait(LOOP_DELAY)


def square_up(speed=-100, time=800):
    """Back into a wall for a moment to straighten the robot.
    Use a negative speed to back up, positive to drive forward into a wall."""
    drive_base.drive(speed, 0)
    wait(time)
    drive_base.stop()
    drive_base.reset()
    hub.imu.reset_heading(0)


def zero_attachment(motor, speed=-200, duty_limit=40):
    """Push an attachment gently against its stop and call that angle 0.
    After this, run_target() positions are repeatable."""
    motor.run_until_stalled(speed, then=Stop.HOLD, duty_limit=duty_limit)
    motor.reset_angle(0)


def drive_until_color(target_color, speed=100, timeout=5000):
    """Drive forward until the color sensor sees target_color.
    Only useful if the sensor can also point at the mat.
    Stops after `timeout` ms as a safety. Returns True if the color was found."""
    sensor = ColorSensor(Port.E)    # set up here so runs work without a sensor
    timer = StopWatch()
    drive_base.drive(speed, 0)
    found = False
    while timer.time() < timeout:
        if sensor.color() == target_color:
            found = True
            break
        wait(10)
    drive_base.stop()
    return found


def finished_signal():
    """Beep and show a happy face when a run finishes."""
    hub.speaker.beep(800, 100)
    hub.display.icon(Icon.HAPPY)

# --- Missions ---
# One function per mission.
# Where a combined file was split, the split points are a best guess.

def m01():  # Drone Survey
    drive_base.straight(700)

def m02():  # Exploding Seeds -- NO CODE YET, only beeps
    hub.speaker.beep()

def m03():  # Flip the Rock -- NO CODE YET, only beeps
    hub.speaker.beep()

def m04():  # Lucky Leaves -- NO CODE YET, only beeps
    hub.speaker.beep()

def m05():  # Reaching Roots (not in a run yet) -- NO CODE YET, only beeps
    hub.speaker.beep()

def m06():  # Leafcutter Frenzy (guess); starts where m15() ends, then drives right
    drive_base.turn(-45)
    drive_base.straight(220)
    drive_base.turn(45)
    drive_base.straight(425)
    drive_base.turn(-45)
    drive_base.straight(800)
    drive_base.straight(-100)
    drive_base.turn(70)
    drive_base.straight(300)
    drive_base.turn(30)
    drive_base.straight(350)

def m07():  # Humongous Fungus (split is a guess)
    left_attachment.run_angle(speed=400, rotation_angle=425)
    drive_base.straight(575)
    left_attachment.run_angle(speed=400, rotation_angle=-175)
    drive_base.straight(-70)
    drive_base.straight(75)
    left_attachment.run_angle(speed=400, rotation_angle=-100)
    drive_base.straight(-320)

def m07_hook():  # M07 from M7_Hook; starts from its own launch position
    drive_base.straight(250)
    drive_base.turn(25)
    left_attachment.run_angle(speed=400, rotation_angle=440)
    drive_base.straight(85)
    drive_base.turn(55)
    drive_base.straight(-150)
    left_attachment.run_angle(speed=400, rotation_angle=-400)

def m07_final():  # M07 (guess), first part of M7_M11_Final
    left_attachment.run_angle(speed=400, rotation_angle=360)
    drive_base.straight(575)
    left_attachment.run_angle(speed=400, rotation_angle=-150)
    drive_base.straight(-75)
    drive_base.straight(75)
    drive_base.straight(-275)

def m08():  # Tangled (not in a run yet) -- NO CODE YET, only beeps
    hub.speaker.beep()

def m09():  # Research Platform (not in a run yet) -- NO CODE YET, only beeps
    hub.speaker.beep()

# Trial route after mission 1. Positive turns are RIGHT; distances are mm.
ROUTE = [
    ("straight", -150),
    ("turn", -90),
    ("straight", 590),  # Latest supplied program uses 590, not 600.
    ("turn", 90),
    ("straight", 440),
    ("turn", -45),
]
ENABLE_BUMP = True  # False = stop after the final 45-degree turn.
BUMP_SPEED = 500    # mm/s; increase in small steps after checking alignment.
BUMP_MAX_MS = 650   # Includes acceleration and approach.
BUMP_MAX_MM = 500   # Estimated wheel travel; wheels can slip.
RETREAT_MM = 60


def move(kind, amount):
    speed = 150 if kind == "straight" else 60
    timeout = 2000 + int(3000 * abs(amount) / speed)
    timer = StopWatch()
    try:
        if kind == "straight":
            drive_base.straight(amount, then=Stop.BRAKE, wait=False)
        else:
            drive_base.turn(amount, then=Stop.BRAKE, wait=False)
        while not drive_base.done():
            if drive_base.stalled():
                raise RuntimeError("Route obstructed: stopped before bump")
            if timer.time() >= timeout:
                raise RuntimeError("Route timed out: stopped before bump")
            wait(10)
    finally:
        drive_base.brake()


def bump():
    start = drive_base.distance()
    timer = StopWatch()
    try:
        drive_base.drive(BUMP_SPEED, 0)
        while timer.time() < BUMP_MAX_MS:
            if abs(drive_base.distance() - start) >= BUMP_MAX_MM:
                break
            if drive_base.stalled():
                break
            wait(10)
    finally:
        drive_base.brake()
    print("Bump ended; visually check that the cover opened.")
    wait(150)
    move("straight", -RETREAT_MM)


def m11():  # Window to the Past (from M1_M6 code); starts where m01() ends
    saved = drive_base.settings()
    drive_base.brake()
    try:
        drive_base.settings(150, 400, 60, 250)
        for kind, amount in ROUTE:
            move(kind, amount)
        if ENABLE_BUMP:
            bump()
        else:
            print("Route complete; bump disabled.")
    finally:
        drive_base.brake()
        drive_base.settings(*saved)

def m11_final():  # M11 (guess), starts where m07_final() ends
    left_attachment.run_angle(speed=400, rotation_angle=425)
    drive_base.turn(-45)
    drive_base.straight(100)
    left_attachment.run_angle(speed=400, rotation_angle=-175)
    drive_base.straight(-340)

def m12():  # Forest Elder (split is a guess); starts where m07() ends
    drive_base.turn(48)
    drive_base.straight(220)
    drive_base.turn(-50)
    drive_base.straight(-100)
    drive_base.turn(75)
    drive_base.turn(25)

def m13():  # Keystone Species -- NO CODE YET, only beeps
    hub.speaker.beep()

def m14():  # Seeds of Renewal (not in a run yet) -- NO CODE YET, only beeps
    hub.speaker.beep()

def m15():  # Biocentric Architecture (guess); starts where m01() ends
    drive_base.straight(-180)
    drive_base.turn(-90)
    drive_base.straight(430)
    left_attachment.run_angle(speed=400, rotation_angle=320)
    drive_base.turn(90)
    drive_base.straight(140)
    drive_base.straight(-200)
    left_attachment.run_angle(speed=400, rotation_angle=-310)

def m15_alone():  # M15 from the M15 file; starts from its own launch position
    drive_base.turn(-47)
    drive_base.straight(515)
    drive_base.turn(-45)
    drive_base.straight(45)
    left_attachment.run_angle(speed=400, rotation_angle=900)
    drive_base.straight(10)
    left_attachment.run_angle(speed=400, rotation_angle=-900)
    drive_base.straight(-20)

# --- Runs ---
def run_1():  # Left: M02, M03 (ends left)
    m02()
    m03()

def run_2():  # Left: M04 (ends left)
    m04()

def run_3():  # Left: M01, M06, M11 (ends right)
    use_original_speeds()
    m01()
    m15()   # not in the run plan, but m06() starts where this ends
    m06()
    # m11() is not called: it starts where m01() ends, not where m06() ends

def run_4():  # Right: M07, M12
    use_original_speeds()
    m01()   # TESTING M01. Afterward put back: m07() then m12()

def run_5():  # Right: M13
    m13()

# --- Run Menu & Launch Loop ---
runs = [run_1, run_2, run_3, run_4, run_5]
current = 0
total = len(runs)

wait_for_release()

while True:
    hub.display.number(current + 1)

    pressed = ()
    while not pressed:
        pressed = hub.buttons.pressed()
        wait(10)

    wait_for_release()

    if Button.RIGHT in pressed:
        current = (current + 1) % total
        hub.speaker.beep(600, 60)
    elif Button.LEFT in pressed:
        current = (current - 1) % total
        hub.speaker.beep(500, 60)
    elif Button.CENTER in pressed:
        hub.speaker.beep(800, 100)
        reset_drive_settings()
        drive_base.reset()          # distance and angle back to 0
        hub.imu.reset_heading(0)    # current direction = 0 degrees
        try:
            runs[current]()
        except RuntimeError as error:  # m11() raises this if blocked; keep the menu running
            print(error)
        stop_all()
        reset_drive_settings()
        finished_signal()
        current = (current + 1) % total  # Auto-advance to next run
