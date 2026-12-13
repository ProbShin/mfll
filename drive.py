"""Driving helpers built on Pybricks DriveBase."""

from pybricks.pupdevices import Motor
from pybricks.parameters import Stop
from pybricks.robotics import DriveBase

import config


class RobotDrive:
    """Wraps the two drive motors in a gyro-assisted DriveBase."""

    def __init__(self):
        self.left = Motor(
            config.LEFT_DRIVE_PORT, config.LEFT_DRIVE_DIRECTION
        )
        self.right = Motor(
            config.RIGHT_DRIVE_PORT, config.RIGHT_DRIVE_DIRECTION
        )
        self.base = DriveBase(
            self.left,
            self.right,
            wheel_diameter=config.WHEEL_DIAMETER_MM,
            axle_track=config.AXLE_TRACK_MM,
        )
        self.base.settings(
            straight_speed=config.STRAIGHT_SPEED,
            straight_acceleration=config.STRAIGHT_ACCELERATION,
            turn_rate=config.TURN_RATE,
            turn_acceleration=config.TURN_ACCELERATION,
        )
        self.base.use_gyro(True)

    def straight(self, distance_mm, then=Stop.HOLD, wait=True):
        """Drive straight for distance_mm (positive = forward).

        Use then=Stop.HOLD to actively hold position after the move,
        Stop.BRAKE to brake passively, or Stop.COAST to let the wheels roll
        on. Use wait=False to continue the program while the robot moves.
        """
        self.base.straight(distance_mm, then=then, wait=wait)

    def turn(self, angle_deg, then=Stop.HOLD, wait=True, absolute=False):
        """Turn in place. Positive = clockwise viewed from above.

        With absolute=False, the robot turns *by* angle_deg. With
        absolute=True, it turns *to* that absolute heading (0 = start).
        """
        self.base.turn(angle_deg, then=then, wait=wait, absolute=absolute)

    def turn_to(self, heading_deg, then=Stop.HOLD, wait=True):
        """Turn to an absolute gyro heading (0 = direction at reset)."""
        self.base.turn(heading_deg, then=then, wait=wait, absolute=True)

    def arc(self, radius_mm, angle_deg=None, distance_mm=None,
            then=Stop.HOLD, wait=True):
        """Drive along a circle. Positive radius curves to the right."""
        self.base.arc(
            radius_mm, angle=angle_deg, distance=distance_mm,
            then=then, wait=wait,
        )

    def drive(self, speed_mm_s, turn_rate_deg_s):
        """Start continuous driving (used with sensors or for ramping)."""
        self.base.drive(speed_mm_s, turn_rate_deg_s)

    def stop(self):
        """Stop and let the wheels spin freely (coast)."""
        self.base.stop()

    def brake(self):
        """Stop with passive braking."""
        self.base.brake()

    def hold(self):
        """Stop and actively hold position."""
        self.base.hold()

    def done(self):
        """True when the current (wait=False) maneuver has finished."""
        return self.base.done()

    def reset(self, distance=0, angle=0):
        """Reset distance and heading. Call while the robot is still."""
        self.base.reset(distance=distance, angle=angle)

    def heading(self):
        """Current heading in degrees (gyro-based when use_gyro is True)."""
        return self.base.angle()

    def distance(self):
        """Estimated distance driven since the last reset, in mm."""
        return self.base.distance()

    def state(self):
        """Return (distance, speed, angle, turn_rate)."""
        return self.base.state()

    def tune_distance_pid(self, kp, ki, kd, deadzone, rate):
        """Adjust the straight-line distance/speed PID controller."""
        self.base.distance_control.pid(kp, ki, kd, deadzone, rate)

    def tune_heading_pid(self, kp, ki, kd, deadzone, rate):
        """Adjust the turn heading/rate PID controller."""
        self.base.heading_control.pid(kp, ki, kd, deadzone, rate)
