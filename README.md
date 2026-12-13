# MFLL FLL SPIKE Prime Robot (Pybricks)

Python project for a FIRST LEGO League Challenge robot built on the LEGO
SPIKE Prime hub, programmed with Pybricks.

## Hardware map

| Function | Port | Device |
| --- | --- | --- |
| Left drive wheel | B | small blue SPIKE wheel |
| Right drive wheel | F | small blue SPIKE wheel |
| Left arm | E | medium motor (may become large) |
| Right arm | A | large motor |
| Sensor 1 | C | color sensor (planned, not yet mounted) |
| Sensor 2 | D | color sensor (planned, not yet mounted) |

Hub orientation: light matrix up, and the A/C/E port side is the robot's
front. In Pybricks terms this is encoded in `config.py` as
`PrimeHub(top_side=Axis.Z, front_side=Axis.Y)` (verify with `port_test.py`).

## Files

- `config.py` — every robot-specific number (ports, directions, geometry,
  speeds, arm angles).
- `drive.py` — straight/turn helpers built on Pybricks `DriveBase`.
- `arms.py` — left and right arm helpers.
- `port_test.py` — identify each motor and confirm direction signs.
- `calibrate.py` — measure wheel diameter and axle track.

## Getting started

1. Install Pybricks firmware on the SPIKE Prime hub from
   https://code.pybricks.com (Chrome or Edge, USB cable for first install).
2. Create a new project in Pybricks Code and add these files, or use the
   Pybricks CLI (`pybricksdev`) to run them from this folder.
3. Run `port_test.py` first and fix the `*_DIRECTION` values in `config.py`
   so every motor moves the way you expect.
4. Run `calibrate.py` and put the measured values into `config.py`.

## Note on multiple files

Pybricks supports multiple `.py` files and normal `import` statements. All
files in a project are downloaded to the hub as one program. Keep imports
absolute (`import config`, `from drive import RobotDrive`); relative imports
are not supported in MicroPython.
