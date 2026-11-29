import cadquery as cq
import math

# Dimensions
rect1_length = 1.40217
rect1_width = 0.062517
rect1_height = 0.75

rect2_length = 1.27174
rect2_width = 0.103421
rect2_height = 0.75

trap_base = 1.33696
trap_top = 1.2  # slightly smaller than base
trap_height = 0.75
trap_depth = 0.12  # slightly longer than rect2_width
trap_angle_deg = 72
trap_angle_rad = math.radians(trap_angle_deg)

# Start building
result = cq.Workplane("XY")

# 1. First rectangle (base)
rect1 = result.box(rect1_length, rect1_width, rect1_height, combine=False)

# 2. Second rectangle (sits on top of first)
# Centered in X, Y, Z on top face of rect1
offset_z2 = rect1_height / 2 + rect2_height / 2
rect2 = (
    rect1
    .workplane(offset=offset_z2)
    .box(rect2_length, rect2_width, rect2_height, combine=False)
)

# 3. Trapezoid (on top of second rectangle)
# The trapezoid is a prism extruded along Y (depth), with a trapezoid profile in the XZ-plane.
# It sits centered above the second rectangle, with its depth (Y) slightly longer than rect2_width.

# Calculate half-widths for base and top
trap_base_half = trap_base / 2
trap_top_half = trap_top / 2
# Height starts at 0, goes up to trap_height
# Vertices: bottom left, bottom right, top right, top left
trap_points = [
    (-trap_base_half, 0),
    (trap_base_half, 0),
    (trap_top_half, trap_height),
    (-trap_top_half, trap_height)
]

# The Z position where the bottom of the trapezoid starts:
offset_z3 = rect1_height + rect2_height

trapezoid = (
    rect2
    .workplane(offset=rect2_height / 2)  # Move to top of rect2
    .center(0, 0)  # Centered
    .sketch()
    .polygon(trap_points)
    .finalize()
    .extrude(trap_depth, both=True)
)

# Move the trapezoid so that its center sits on top of the second rectangle
# Since we extruded both ways, the center is already aligned

# Combine all parts into a single solid
final = trapezoid

# Export as STL
final.val().exportStl("CoT_RS.stl")