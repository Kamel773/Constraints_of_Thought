import cadquery as cq
import math
# Dimensions per request
# Base rectangle
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
# Second rectangle (top of base)
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
# Trapezoid (isosceles, on top of second rectangle)
trap_base = 1.33696  # Bottom width (X) at base
trap_top = trap_base - 0.05  # Slightly smaller than base
trap_height = 0.75
trap_angle_deg = 72  # For reference only (not used in direct calculation)
trap_width = second_width + 0.02  # Y-direction, slightly longer than second rectangle
# Build base rectangle
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Add second rectangle, centered in X, centered in Y
# Second rectangle sits directly on top of the base
second_z = base_height / 2 + second_height / 2
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(0, 0, second_z))
    .box(second_length, second_width, second_height)
)
# Add trapezoid on top of second rectangle
# Trapezoid is centered in X and Y
trap_z = base_height + second_height  # Top surface of second rectangle
# Trapezoid profile points (in XY plane, z = trap_z)
half_base = trap_base / 2
half_top = trap_top / 2
half_width = trap_width / 2
trap_pts = [
    (-half_base, -half_width),  # bottom left
    (half_base, -half_width),   # bottom right
    (half_top, half_width),     # top right
    (-half_top, half_width)     # top left
]
# Place the trapezoid profile on the top face of the second rectangle
trap_solid = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, trap_z))
    .polyline(trap_pts)
    .close()
    .extrude(trap_height)
)
result = result.union(trap_solid)
# Export final solid
result.val().exportStl("MCTS_with_Const.stl")
