import cadquery as cq
import math

# Parameters
top_length = 0.240157
bottom_length = 0.628103
height = 0.722001
extrude_height = 0.011084
top_shift = 0.009237  # right shift of the top edge
final_left_shift = 0.018474
base_angle_deg = 70
base_angle = math.radians(base_angle_deg)

# Calculate half-lengths
half_bottom = bottom_length / 2
half_top = top_length / 2

# The bottom edge is centered at (0,0), so its endpoints:
bottom_left = (-half_bottom, 0)
bottom_right = (half_bottom, 0)

# The top edge is horizontally centered and shifted right by top_shift
# Center of top edge:
top_center_x = top_shift

top_left = (top_center_x - half_top, height)
top_right = (top_center_x + half_top, height)

# Double-check the base angle: The non-parallel edges should be at ~70° from the base
# But since height and bases are given, we use these directly.

# Sketch the trapezium and extrude
result = (
    cq.Workplane("XY")
    .polyline([bottom_left, bottom_right, top_right, top_left])
    .close()
    .extrude(extrude_height)
    .translate((-final_left_shift, 0, 0))
)

# Export to STL
result.val().exportStl("ToT.stl")