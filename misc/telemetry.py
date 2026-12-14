"""Live telemetry for the FLL robot.

Run from the project folder:

    ./pb run ble telemetry.py

Prints every configured motor's angle and speed, the IMU heading and tilt, and
the battery voltage twice per second. The heading is also shown on the hub's
light matrix so you can read it while holding the robot.

Stop with the hub center button or Ctrl+C in the terminal.

Note: Pybricks has no API that reports which device sits on which port, so the
ports are probed once at startup by trying to construct a Motor and catching
OSError(ENODEV).
"""

from pybricks.hubs import PrimeHub
from pybricks.parameters import Port
from pybricks.pupdevices import Motor
from pybricks.tools import wait

import config

try:
    from uerrno import ENODEV
except ImportError:
    ENODEV = 19

PERIOD_MS = 500
BATTERY_EVERY = 10  # print battery once every N samples


def probe(label, port, direction):
    """Return a Motor if something answers on this port, else None."""
    try:
        motor = Motor(port, direction)
    except OSError as ex:
        if ex.errno == ENODEV:
            print("probe  " + label + " " + str(port) + " : empty")
            return None
        print("probe  " + label + " " + str(port) + " : OSError " + str(ex.errno))
        return None
    print("probe  " + label + " " + str(port) + " : motor OK")
    return motor


def main():
    hub = PrimeHub(top_side=config.HUB_TOP_SIDE, front_side=config.HUB_FRONT_SIDE)

    print("--- port probe ---")
    left_drive = probe("L-drive", config.LEFT_DRIVE_PORT, config.LEFT_DRIVE_DIRECTION)
    right_drive = probe("R-drive", config.RIGHT_DRIVE_PORT, config.RIGHT_DRIVE_DIRECTION)
    left_arm = probe("L-arm  ", config.LEFT_ARM_PORT, config.LEFT_ARM_DIRECTION)
    right_arm = probe("R-arm  ", config.RIGHT_ARM_PORT, config.RIGHT_ARM_DIRECTION)
    print("------------------")
    print("waiting for IMU to calibrate ...")
    while not hub.imu.ready():
        wait(100)
    print("IMU ready. streaming (center button stops)")

    samples = 0
    while True:
        heading = hub.imu.heading()
        pitch, roll = hub.imu.tilt()

        line = "h=" + str(int(heading))
        line += " tilt=" + str(pitch) + "/" + str(roll)

        if left_drive:
            line += "  A_" + str(config.LEFT_DRIVE_PORT) + "=" + str(left_drive.angle())
        if right_drive:
            line += "  A_" + str(config.RIGHT_DRIVE_PORT) + "=" + str(right_drive.angle())
        if left_arm:
            line += "  A_" + str(config.LEFT_ARM_PORT) + "=" + str(left_arm.angle())
        if right_arm:
            line += "  A_" + str(config.RIGHT_ARM_PORT) + "=" + str(right_arm.angle())

        if samples % BATTERY_EVERY == 0:
            line += "  [" + str(hub.battery.voltage()) + " mV]"

        print(line)
        hub.display.number(int(heading))

        samples += 1
        wait(PERIOD_MS)


main()
