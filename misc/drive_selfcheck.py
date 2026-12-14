"""Quick drive self-check: forward, pause, backward.

Put the robot on a clear stretch of floor (about 1 m is plenty). If the
first move goes backward instead of forward, we need to flip one or both
drive motor directions in config.py.
"""

from pybricks.hubs import PrimeHub
from pybricks.tools import wait

import config
from drive import RobotDrive

hub = PrimeHub(
    top_side=config.HUB_TOP_SIDE, front_side=config.HUB_FRONT_SIDE
)
drive = RobotDrive(use_gyro=False)

print("Drive self-check: forward 200 mm, then backward 200 mm")

drive.reset()
wait(500)

print("forward")
drive.straight(200)

wait(500)

print("backward")
drive.straight(-200)

print("done")
