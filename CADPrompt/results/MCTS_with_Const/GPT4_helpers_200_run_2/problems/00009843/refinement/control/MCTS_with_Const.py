import cadquery as cq
import math
# Base rectangle parameters
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
# Second rectangle parameters
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
# Compute offsets for centering second rectangle on the base
second_offset_x = (base_length - second_length) / 2
second_offset_y = (base_width - second_width) / 2
# Trapezoid parameters
trap_base = 1.33696
trap_height = 0.75
trap_angle_deg = 72
trap_top = trap_base - 0.05  # top width slightly smaller than base
trap_width = second_width + 0.02  # slightly greater than second rectangle width
half_base = trap_base / 2
half_top = trap_top / 2
half_width = trap_width / 2
trap_pts = [
    (-half_base, -half_width),
    (half_base, -half_width),
    (half_top, half_width),
    (-half_top, half_width)
]
# Build base
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Build second rectangle on top, centered over base
result = result.faces(">Z").workplane(centerOption="CenterOfMass")
result = result.box(second_length, second_width, second_height)
# Build trapezoid on top of second rectangle, centered in X, Y
result = result.faces(">Z").workplane(centerOption="CenterOfMass")
result = result.polyline(trap_pts).close().extrude(trap_height)
result.val().exportStl("MCTS_with_Const.stl")
