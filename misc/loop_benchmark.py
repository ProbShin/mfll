"""Measure how fast Python loops run on your hub.

Run this after flashing Pybricks. It counts three different loops in one
second: an empty loop, a loop that reads motor angles and the gyro, and a
10 ms timed loop. Results are printed once at the end, not inside the loop,
because print() itself slows the loop down.
"""

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.tools import StopWatch, wait

import config

hub = PrimeHub(
    top_side=config.HUB_TOP_SIDE, front_side=config.HUB_FRONT_SIDE
)
left = Motor(config.LEFT_DRIVE_PORT, config.LEFT_DRIVE_DIRECTION)
right = Motor(config.RIGHT_DRIVE_PORT, config.RIGHT_DRIVE_DIRECTION)


def empty_loop_rate(duration_ms=1000):
    watch = StopWatch()
    count = 0
    while watch.time() < duration_ms:
        count += 1
    return count


def sensor_loop_rate(duration_ms=1000):
    watch = StopWatch()
    count = 0
    while watch.time() < duration_ms:
        left.angle()
        right.angle()
        hub.imu.heading()
        count += 1
    return count


def timed_loop_rate(interval_ms=10, duration_ms=1000):
    watch = StopWatch()
    count = 0
    while watch.time() < duration_ms:
        wait(interval_ms)
        count += 1
    return count


print("Empty loop iterations in 1 s:", empty_loop_rate())
print("Loop with 3 sensor reads in 1 s:", sensor_loop_rate())
print("10 ms timed loop iterations in 1 s:", timed_loop_rate(10))
