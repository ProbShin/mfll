"""Shared hardware objects."""

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase

import config

hub = PrimeHub(
    top_side=config.HUB_TOP_SIDE,
    front_side=config.HUB_FRONT_SIDE,
)

left_motor = Motor(
    config.LEFT_DRIVE_PORT, config.LEFT_DRIVE_DIRECTION
)
right_motor = Motor(
    config.RIGHT_DRIVE_PORT, config.RIGHT_DRIVE_DIRECTION
)

drive_base = DriveBase(
    left_motor,
    right_motor,
    wheel_diameter=config.WHEEL_DIAMETER_MM,
    axle_track=config.AXLE_TRACK_MM,
)

drive_base.settings(
    straight_speed=config.STRAIGHT_SPEED,
    straight_acceleration=config.STRAIGHT_ACCELERATION,
    turn_rate=config.TURN_RATE,
    turn_acceleration=config.TURN_ACCELERATION,
)

# TODO: switch to True after the gyro heading direction has been verified.
drive_base.use_gyro(False)

left_arm = Motor(config.LEFT_ARM_PORT, config.LEFT_ARM_DIRECTION)
right_arm = Motor(config.RIGHT_ARM_PORT, config.RIGHT_ARM_DIRECTION)

# Sensors will be added here when C and D are mounted.
