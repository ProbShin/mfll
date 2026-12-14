"""Measure wheel diameter and axle track.

How to use:
1. Put the robot next to a ruler or tape measure and mark its start position.
2. Press CENTER: the robot drives STRAIGHT_DISTANCE_MM forward. Measure how
   far it really went. New wheel diameter =
       WHEEL_DIAMETER_MM * (actual distance / commanded distance).
   Update config.py and re-run until the error is small.
3. Press RIGHT: the robot turns TURN_DEGREES in place. If it turns too far,
   reduce AXLE_TRACK_MM. If it turns too little, increase AXLE_TRACK_MM.
4. Press LEFT at any time to stop.
"""

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait

import config

STRAIGHT_DISTANCE_MM = 500
TURN_DEGREES = 360

hub = PrimeHub(
    top_side=config.HUB_TOP_SIDE, front_side=config.HUB_FRONT_SIDE
)
left = Motor(config.LEFT_DRIVE_PORT, config.LEFT_DRIVE_DIRECTION)
right = Motor(config.RIGHT_DRIVE_PORT, config.RIGHT_DRIVE_DIRECTION)

drive = DriveBase(
    left,
    right,
    wheel_diameter=config.WHEEL_DIAMETER_MM,
    axle_track=config.AXLE_TRACK_MM,
)
drive.settings(
    straight_speed=config.STRAIGHT_SPEED,
    straight_acceleration=config.STRAIGHT_ACCELERATION,
    turn_rate=config.TURN_RATE,
    turn_acceleration=config.TURN_ACCELERATION,
)
drive.use_gyro(True)

print("CENTER: drive straight", STRAIGHT_DISTANCE_MM, "mm")
print("RIGHT: turn", TURN_DEGREES, "deg")
print("LEFT: stop")

last_buttons = set()
while True:
    pressed = hub.buttons.pressed()
    newly_pressed = pressed - last_buttons

    if Button.CENTER in newly_pressed:
        drive.reset()
        wait(250)
        drive.straight(STRAIGHT_DISTANCE_MM, then=Stop.HOLD, wait=True)

    if Button.RIGHT in newly_pressed:
        drive.reset()
        wait(250)
        drive.turn(TURN_DEGREES, then=Stop.HOLD, wait=True)

    if Button.LEFT in newly_pressed:
        drive.stop()

    last_buttons = pressed
    wait(20)
