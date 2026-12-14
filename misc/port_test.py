"""Identify each motor and confirm direction signs.

Run this first. The hub display shows which device is selected (1-4) and the
console prints its name. CENTER cycles to the next device, RIGHT jogs the
selected motor in its positive direction, LEFT jogs it in the negative
direction.
"""

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Stop
from pybricks.tools import wait

import config

hub = PrimeHub(
    top_side=config.HUB_TOP_SIDE, front_side=config.HUB_FRONT_SIDE
)
# The center button is used to cycle devices, so use the side Bluetooth
# button as the program stop button instead.
hub.system.set_stop_button(Button.BLUETOOTH)

devices = [
    ("Left drive", Motor(config.LEFT_DRIVE_PORT, config.LEFT_DRIVE_DIRECTION), 180),
    ("Right drive", Motor(config.RIGHT_DRIVE_PORT, config.RIGHT_DRIVE_DIRECTION), 180),
    ("Left arm", Motor(config.LEFT_ARM_PORT, config.LEFT_ARM_DIRECTION), 45),
    ("Right arm", Motor(config.RIGHT_ARM_PORT, config.RIGHT_ARM_DIRECTION), 45),
]

index = 0
hub.display.number(index + 1)
print("Selected:", devices[index][0])
print("CENTER = next device, RIGHT = positive jog, LEFT = negative jog")


def jog(motor, angle):
    motor.run_angle(300, angle, then=Stop.HOLD, wait=False)


last_buttons = set()
while True:
    pressed = hub.buttons.pressed()
    newly_pressed = pressed - last_buttons

    if Button.CENTER in newly_pressed:
        index = (index + 1) % len(devices)
        hub.display.number(index + 1)
        print("Selected:", devices[index][0])

    if Button.RIGHT in newly_pressed:
        jog(devices[index][1], devices[index][2])

    if Button.LEFT in newly_pressed:
        jog(devices[index][1], -devices[index][2])

    last_buttons = pressed
    wait(20)
