import cadquery as cq

# Base rectangle
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Second rectangle (on top of base)
second_length = 1.27174
second_width = 0.103421  # slightly larger than base width
second_height = 0.75

# Position: center X and Y, on top of base
result = result.union(
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .box(second_length, second_width, second_height)
)

# Trapezoid on top of second rectangle
trap_base = 1.33696  # bottom width
trap_top = 1.29696   # slightly smaller than base
trap_height = 0.75
trap_depth = 0.12     # slightly greater than second_width

# Calculate Y offset so trapezoid is centered
trap_points = [
    (-trap_base/2, -trap_depth/2),
    (trap_base/2, -trap_depth/2),
    (trap_top/2, trap_depth/2),
    (-trap_top/2, trap_depth/2)
]

result = result.union(
    cq.Workplane("XY")
    .workplane(offset=base_height + second_height)
    .polyline(trap_points)
    .close()
    .extrude(trap_height)
)

result.val().exportStl("MCTS_with_Const.stl")
