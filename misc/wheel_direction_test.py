"""Test only the two drive wheels, one at a time and together.

Keep the robot lifted so the wheels can spin freely.
- CENTER: cycle between Left drive, Right drive, and Both drives.
- RIGHT: jog the selected wheel(s) in the positive direction.
- LEFT: jog in the negative direction.
- Bluetooth button (side): stop the program.
"""

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Stop
from pybricks.tools import wait

import config

hub = PrimeHub(
    top_side=config.HUB_TOP_SIDE, front_side=config.HUB_FRONT_SIDE
)
hub.system.set_stop_button(Button.BLUETOOTH)

left = Motor(config.LEFT_DRIVE_PORT, config.LEFT_DRIVE_DIRECTION)
right = Motor(config.RIGHT_DRIVE_PORT, config.RIGHT_DRIVE_DIRECTION)

devices = [
    ("Left drive", left),
    ("Right drive", right),
    ("Both drives", None),
]

index = 0
hub.display.number(index + 1)
print("Selected:", devices[index][0])
print("CENTER = next, RIGHT = positive jog, LEFT = negative jog")


def jog(angle):
    if devices[index][1] is None:
        left.run_angle(300, angle, then=Stop.HOLD, wait=False)
        right.run_angle(300, angle, then=Stop.HOLD, wait=False)
    else:
        devices[index][1].run_angle(300, angle, then=Stop.HOLD, wait=False)


last_buttons = set()
while True:
    pressed = hub.buttons.pressed()
    newly_pressed = pressed - last_buttons

    if Button.CENTER in newly_pressed:
        index = (index + 1) % len(devices)
        hub.display.number(index + 1)
        print("Selected:", devices[index][0])

    if Button.RIGHT in newly_pressed:
        jog(180)

    if Button.LEFT in newly_pressed:
        jog(-180)

    last_buttons = pressed
    wait(20)
