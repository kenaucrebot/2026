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
drive_base = DriveBase(left_drive, right_drive, wheel_diameter=63, axle_track=125) # was 56, 129
drive_base.use_gyro(True)



right_attachment.run_angle(speed=800, rotation_angle=-90) # mission 2
drive_base.straight(355) # mission 2
drive_base.straight(-355) # mission 2
drive_base.turn (55) # mission 2 or 3
drive_base.straight(550) # mission 3
right_attachment.run_angle(speed=800, rotation_angle=-230) # mission 3
drive_base.straight(-26) # mission 3
right_attachment.run_angle(speed=400, rotation_angle=-172) # mission 3
drive_base.straight(-200) # mission 3
drive_base.turn(-55) # mission 3









