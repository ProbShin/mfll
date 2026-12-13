"""Quick tour of the Pybricks capabilities you asked about.

Run this after flashing Pybricks, only when the robot has room to move.
It goes forward/backward, shows HOLD vs COAST, turns relative and absolute,
and demonstrates a non-blocking move followed by a parallel move using
multitask.
"""

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Stop
from pybricks.tools import multitask, wait

import config
from drive import RobotDrive

hub = PrimeHub(
    top_side=config.HUB_TOP_SIDE, front_side=config.HUB_FRONT_SIDE
)
drive = RobotDrive()


async def beep_while_moving():
    """Play three short beeps while the robot turns."""
    for _ in range(3):
        await hub.speaker.beep(600, 80)
        await wait(200)


print("Press CENTER to start the capability demo.")
while Button.CENTER not in hub.buttons.pressed():
    wait(20)

drive.reset()
wait(300)

# 1. Forward with acceleration/deceleration, then actively hold.
drive.straight(300)

# 2. Backward, then brake.
drive.straight(-300, then=Stop.BRAKE)

# 3. Coast at the end instead of holding (for smooth follow-on moves).
drive.straight(200, then=Stop.COAST)
wait(500)
drive.brake()

# 4. Turn relative, then turn back to the absolute heading 0.
drive.turn(90)
drive.turn_to(0)

# 5. Non-blocking move: start driving and do something else until it is done.
drive.straight(250, wait=False)
while not drive.done():
    wait(10)

# 6. Parallel moves with multitask: turn while beeping.
#    (For an arm + drive example, replace the beep coroutine with an arm move.)
await multitask(drive.base.turn(90, then=Stop.HOLD, wait=True), beep_while_moving())

# 7. PID knobs are exposed for later tuning:
#    drive.tune_distance_pid(kp=..., ki=..., kd=..., deadzone=..., rate=...)
#    drive.tune_heading_pid(kp=..., ki=..., kd=..., deadzone=..., rate=...)

print("Done.")
