"""Test the button rules for the competition menu.

The motor spins continuously at a low duty cycle so it is easy to hold the
robot safely.

- CENTER should NOT stop the program.
- LEFT + RIGHT pressed together SHOULD stop the program.
"""

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port
from pybricks.tools import wait

hub = PrimeHub()
hub.system.set_stop_button((Button.LEFT, Button.RIGHT))

motor = Motor(Port.B, Direction.CLOCKWISE)
motor.run(10)

print("Motor spinning at 30% duty")
print("CENTER should NOT stop the program")
print("LEFT+RIGHT together should STOP it")

last_center = False
while True:
    # pressed = hub.buttons.pressed()
    # center_now = Button.CENTER in pressed
    # if center_now and not last_center:
    #     print("CENTER pressed - still running")
    # last_center = center_now
    wait(20)
