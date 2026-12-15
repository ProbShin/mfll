"""Robot-wide configuration."""

from pybricks.parameters import Axis, Color, Direction, Port

# Hub orientation. Light matrix faces up, and the A/C/E port side is forward.
HUB_TOP_SIDE = Axis.Z
HUB_FRONT_SIDE = Axis.Y

# Drive motors.
LEFT_DRIVE_PORT = Port.B
RIGHT_DRIVE_PORT = Port.F
LEFT_DRIVE_DIRECTION = Direction.CLOCKWISE
RIGHT_DRIVE_DIRECTION = Direction.COUNTERCLOCKWISE

# Arm motors. TODO: confirm arm directions when arm content is added.
LEFT_ARM_PORT = Port.E
RIGHT_ARM_PORT = Port.A
LEFT_ARM_DIRECTION = Direction.CLOCKWISE
RIGHT_ARM_DIRECTION = Direction.CLOCKWISE

# Drive geometry.
WHEEL_DIAMETER_MM = 55.7
AXLE_TRACK_MM = 160.0

# Drive performance.
STRAIGHT_SPEED = 400
STRAIGHT_ACCELERATION = (800, 600)
TURN_RATE = 180
TURN_ACCELERATION = (360, 300)

# Menu status light colors.
READY_LIGHT = Color.WHITE
INIT_LIGHT = Color.RED
