# Mission:        _____M8_M4_partM12cane_______________
# Start position: _____Right side home base______
# Attachment:     ____fork flip attachment 
# Points:         _20+20+30 = 70pts__

from pybricks.hubs import PrimeHub
from pybricks.iodevices import XboxController
from pybricks.parameters import Button, Direction, Port, Stop, Icon, Side, Color
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# Set up.
hub = PrimeHub()
# sensor = ColorSensor(Port.E)
left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, wheel_diameter=56, axle_track=129)
drive_base.use_gyro(True)
left_attachment = Motor(Port.C, Direction.CLOCKWISE)
right_attachment = Motor(Port.D, Direction.CLOCKWISE)

def reset_drive_setting():
    drive_base.settings(straight_speed=200, straight_acceleration=563, turn_rate=125, turn_acceleration=565)

def set_drive_speed(ds=250):
    drive_base.settings(straight_speed=ds)


# define functions...

def main():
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

main()
