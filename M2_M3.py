from pybricks.hubs import PrimeHub
from pybricks.parameters import Button, Direction, Port, Icon
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import wait


hub = PrimeHub()
left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
left_attachment = Motor(Port.C, Direction.CLOCKWISE)
right_attachment = Motor(Port.D, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, wheel_diameter=63, axle_track=125)
#drive_base = DriveBase(left_drive, right_drive, wheel_diameter=56, axle_track=129)
drive_base.use_gyro(True)


def reset_drive_setting():
    drive_base.settings(straight_speed=250, straight_acceleration=563, turn_rate=125, turn_acceleration=565)

def set_drive_speed(ds=250):
    drive_base.settings(straight_speed=ds)


#right_attachment.run_angle(speed=800, rotation_angle=-90)
#drive_base.straight(355)
#drive_base.straight(-355)
#drive_base.turn (55)
#drive_base.straight(550)
#right_attachment.run_angle(speed=800, rotation_angle=-230)
#drive_base.straight(-26)
#right_attachment.run_angle(speed=400, rotation_angle=-172)
#drive_base.straight(-200)
#drive_base.turn(-55)

def main():
    hub.speaker.beep()
    right_attachment.run_angle(speed=800, rotation_angle=-70)
    set_drive_speed(250)
    drive_base.straight(355)
    set_drive_speed(450)
    drive_base.straight(-355)
    drive_base.turn (54)
    set_drive_speed(450)
    drive_base.straight(555) 
    right_attachment.run_angle(speed=800, rotation_angle=-230)
    drive_base.straight(-26)
    right_attachment.run_angle(speed=400, rotation_angle=-172)
    set_drive_speed(450)
    drive_base.straight(-500)

main()









