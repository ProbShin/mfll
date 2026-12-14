"""Robot-wide configuration.

Every robot-specific number lives here so mission code stays readable. After
running port_test.py and calibrate.py, update the values marked TODO.
"""

from pybricks.parameters import Axis, Direction, Port

# --- Hub orientation ------------------------------------------------------
# Light matrix faces up. The A/C/E port side is the robot's FRONT.
# In Pybricks the "front side" is the side with the USB port. With A/C/E
# forward, the USB port ends up on the robot's LEFT (+Y).
HUB_TOP_SIDE = Axis.Z
HUB_FRONT_SIDE = Axis.Y  # if heading reads backwards, try -Axis.Y

# --- Drive motors ---------------------------------------------------------
LEFT_DRIVE_PORT = Port.B
RIGHT_DRIVE_PORT = Port.F

# Direction that rolls each wheel FORWARD. These are starting guesses; confirm
# with port_test.py and flip one or both if a wheel rolls backward.
LEFT_DRIVE_DIRECTION = Direction.CLOCKWISE
RIGHT_DRIVE_DIRECTION = Direction.COUNTERCLOCKWISE

# --- Drive geometry -------------------------------------------------------
# Measured circumference 17.5 cm -> diameter = 175 / pi ~= 55.7 mm.
# Re-check with calibrate.py occasionally, because tire wear and robot
# weight change the effective diameter.
WHEEL_DIAMETER_MM = 55.7

# Center-to-center distance between the two drive wheels (16 cm).
AXLE_TRACK_MM = 160.0

# --- Drive performance ----------------------------------------------------
STRAIGHT_SPEED = 400  # mm/s

# Acceleration and deceleration. Use (accel, decel) to make the robot
# accelerate gently and brake harder (or vice versa).
STRAIGHT_ACCELERATION = (800, 600)  # mm/s^2

TURN_RATE = 180  # deg/s
TURN_ACCELERATION = (360, 300)  # deg/s^2

# --- Arm motors -----------------------------------------------------------
LEFT_ARM_PORT = Port.E
RIGHT_ARM_PORT = Port.A

# Direction that RAISES each arm. Confirm with port_test.py.
LEFT_ARM_DIRECTION = Direction.CLOCKWISE
RIGHT_ARM_DIRECTION = Direction.CLOCKWISE

# Motor speeds in deg/s. Medium motor can spin faster than the large motor.
LEFT_ARM_SPEED = 250
RIGHT_ARM_SPEED = 180

# Arm target angles in motor degrees. TODO: measure with calibrate.py and set
# these to the real "up" and "down" positions.
LEFT_ARM_UP_ANGLE = 0
LEFT_ARM_DOWN_ANGLE = 0
RIGHT_ARM_UP_ANGLE = 0
RIGHT_ARM_DOWN_ANGLE = 0

# --- Motion profiles ------------------------------------------------------
# Named presets so mission code says WHAT kind of move it wants instead of
# repeating three numbers at every call site.
#
#   drive.straight(500, **config.STRAIGHT_PROFILES["precise"])
#   drive.turn(-90, **config.TURN_PROFILES["precise"])
#
# "acceleration" may be a single number (same for accel and decel) or a
# (accel, decel) tuple.
STRAIGHT_PROFILES = {
    # Slow and gentle: for aligning to a model, pushing a mission model, or
    # the last approach where overshoot would ruin placement.
    "creep": {"speed": 100, "acceleration": (150, 120)},
    # Default for most mission moves: accurate but still reasonably quick.
    "precise": {"speed": 250, "acceleration": (300, 250)},
    # Balanced: long-ish travel where precision is less critical.
    "normal": {"speed": 400, "acceleration": (800, 600)},
    # Fast return to base or a far corner. Do not use for scoring moves.
    "sprint": {"speed": 700, "acceleration": (1500, 1200)},
}

TURN_PROFILES = {
    "creep": {"rate": 60, "acceleration": (100, 80)},
    "precise": {"rate": 120, "acceleration": (200, 180)},
    "normal": {"rate": 180, "acceleration": (360, 300)},
    "sprint": {"rate": 300, "acceleration": (600, 500)},
}
