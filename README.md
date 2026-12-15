# MFLL FLL SPIKE Prime Robot (Pybricks)

FIRST LEGO League Challenge robot built on the LEGO SPIKE Prime hub and
programmed with Pybricks.

## Status

Design decisions are recorded in [bluePrint.md](bluePrint.md). The following
files are planned but not created yet:

- `main.py` — menu and run dispatch
- `config.py` — constants and shared values
- `robot.py` — shared hardware objects
- `runs.py` — run definitions
- `missions.py` — task and grouped-task functions

Earlier exploratory code has been moved to `misc/`.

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
front. This will be encoded in `config.py` as
`PrimeHub(top_side=Axis.Z, front_side=Axis.Y)`.

## Tools

- `pb` — project-local wrapper for `pybricksdev`. Defaults to hub
  **BergBergBerg**; override with `--name`.

```bash
./pb run ble misc/button_test.py
```

- `.venv` — isolated Python 3.12 environment with `pybricksdev` installed.
