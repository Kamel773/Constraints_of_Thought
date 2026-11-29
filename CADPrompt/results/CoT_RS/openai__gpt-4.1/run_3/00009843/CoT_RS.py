import cadquery as cq
import math

# Dimensions
rect1_length = 1.40217
rect1_width = 0.062517
rect1_height = 0.75

rect2_length = 1.27174
rect2_width = 0.103421
rect2_height = 0.75

trap_base = 1.33696  # bottom width
trap_top = 1.24      # slightly smaller than base
trap_height = 0.75
trap_angle = 72  # degrees (between legs)

# Start with the first rectangle (box)
part1 = cq.Workplane("XY").box(rect1_length, rect1_width, rect1_height)

# Position the second rectangle on top of the first
# It is centered in length, but width is slightly smaller
z2 = rect1_height / 2 + rect2_height / 2
part2 = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, z2))
    .box(rect2_length, rect2_width, rect2_height)
)

# Position the trapezoid on top of the second rectangle
z3 = rect1_height + rect2_height / 2 + trap_height / 2

# Calculate the coordinates for the trapezoid on the XY plane
# Centered at (0,0)
trap_base_half = trap_base / 2
trap_top_half = trap_top / 2
trap_height2d = trap_height  # Height in XY plane, will extrude along Z

# Define points for the isosceles trapezoid (lying in XY, extrude along Z)
trap_pts = [
    (-trap_base_half, -trap_height2d/2),
    (trap_base_half, -trap_height2d/2),
    (trap_top_half, trap_height2d/2),
    (-trap_top_half, trap_height2d/2),
]

# The width (Y) of the trapezoid should be slightly larger than rect2_width
trap_depth = rect2_width + 0.01

trap = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, z3))
    .polyline(trap_pts)
    .close()
    .extrude(trap_depth)
)

# Combine all parts
result = part1.union(part2).union(trap)

# Export to STL
result.val().exportStl("CoT_RS.stl")
