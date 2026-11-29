import cadquery as cq
import math

# Parameters
rect1_length = 1.40217
rect1_width = 0.062517
rect1_height = 0.75

rect2_length = 1.27174
rect2_width = 0.103421
rect2_height = 0.75

# Trapezoid parameters
trap_base = 1.33696  # bottom width (on top of second rectangle)
trap_top = 1.30      # top width (slightly smaller than base)
trap_height = 0.75
trap_width = 0.12    # slightly longer than rect2_width
trap_angle = 72      # degrees (angle at base corners)

# Start the model
# 1. First rectangle
part1 = (
    cq.Workplane("XY")
    .box(rect1_length, rect1_width, rect1_height, centered=(True, True, False))
)

# 2. Second rectangle on top, centered in X, Y
part2 = (
    cq.Workplane("XY")
    .workplane(offset=rect1_height)
    .box(rect2_length, rect2_width, rect2_height, centered=(True, True, False))
)

# 3. Trapezoid on top of second rectangle
# Calculate the y positions for the trapezoid profile
trap_y = trap_width / 2

# Vertices for the trapezoid (XY plane, centered at origin)
trap_points = [
    (-trap_base / 2, -trap_y),
    (trap_base / 2, -trap_y),
    (trap_top / 2, trap_y),
    (-trap_top / 2, trap_y)
]

part3 = (
    cq.Workplane("XY")
    .workplane(offset=rect1_height + rect2_height)
    .polyline(trap_points)
    .close()
    .extrude(trap_height, both=False)
)

# Combine all parts
result = part1.union(part2).union(part3)

# Export to STL
result.val().exportStl("CoT.stl")
