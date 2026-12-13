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
