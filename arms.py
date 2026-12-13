"""Arm helpers for the two front arms."""

from pybricks.pupdevices import Motor
from pybricks.parameters import Stop

import config


class Arm:
    """A single motor-driven arm with calibrated up/down positions."""

    def __init__(self, motor, speed, up_angle, down_angle):
        self.motor = motor
        self.speed = speed
        self.up_angle = up_angle
        self.down_angle = down_angle

    def up(self, wait=True):
        self.motor.run_target(self.speed, self.up_angle, then=Stop.HOLD, wait=wait)

    def down(self, wait=True):
        self.motor.run_target(
            self.speed, self.down_angle, then=Stop.HOLD, wait=wait
        )

    def to_angle(self, angle, wait=True):
        """Move to an arbitrary angle for calibration and testing."""
        self.motor.run_target(self.speed, angle, then=Stop.HOLD, wait=wait)

    def stop(self):
        self.motor.stop()


class RobotArms:
    """Left and right arms together."""

    def __init__(self):
        self.left = Arm(
            Motor(config.LEFT_ARM_PORT, config.LEFT_ARM_DIRECTION),
            config.LEFT_ARM_SPEED,
            config.LEFT_ARM_UP_ANGLE,
            config.LEFT_ARM_DOWN_ANGLE,
        )
        self.right = Arm(
            Motor(config.RIGHT_ARM_PORT, config.RIGHT_ARM_DIRECTION),
            config.RIGHT_ARM_SPEED,
            config.RIGHT_ARM_UP_ANGLE,
            config.RIGHT_ARM_DOWN_ANGLE,
        )
