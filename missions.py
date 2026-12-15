"""Mission functions.

Each mission receives a ctx dictionary and a stage string. stage is "init"
for the preparation phase and "run" for the actual mission.
"""

from pybricks.tools import wait

from robot import left_arm, right_arm


def t2_ExpoSed(ctx, stage):
    """Run A."""
    left_arm.stop()
    right_arm.stop()

    if stage == "init":
        # TODO: add real arm init targets and speeds later.
        return

    wait(1000)


def t3_drone(ctx, stage):
    """Run b."""
    left_arm.stop()
    right_arm.stop()

    wait(1000)
