from pybricks.hubs import PrimeHub
from pybricks.parameters import Button, Direction, Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import wait

hub = PrimeHub()
left_drive = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_drive = Motor(Port.B, Direction.CLOCKWISE)
drive_base = DriveBase(left_drive, right_drive, wheel_diameter=63, axle_track=125) # was 56, 129
drive_base.use_gyro(True)
left_attachment = Motor(Port.C, Direction.CLOCKWISE)
right_attachment = Motor(Port.D, Direction.CLOCKWISE)


drive_base.straight(755)
drive_base.turn(90)
drive_base.straight(160)
right_attachment.run_angle(2000, 100)
right_attachment.run_angle(1000, -90)
drive_base.straight(-60)
drive_base.turn(90)
drive_base.straight(24)
drive_base.turn(90)
drive_base.straight(970)
drive_base.turn(-20)
drive_base.straight(120)
drive_base.turn(95)
right_attachment.run_angle(1000, 50)
drive_base.straight(70)
right_attachment.run_angle(2000, 120)
drive_base.straight(-20)
right_attachment.run_angle(2000, -110)
drive_base.straight(-140)
drive_base.turn(-90)
drive_base.straight(330)
drive_base.turn(66)
drive_base.straight(320)
right_attachment.run_angle(2000, 100)
drive_base.straight(-100)
drive_base.turn(40)
drive_base.straight(-600)

