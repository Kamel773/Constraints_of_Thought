import cadquery as cq

# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = 0.525
trap_short_base = 0.3
trap_height = 0.1125
extrude_depth = rect_width

# Base rectangle block (centered at origin)
base = cq.Workplane("XY").box(rect_length, rect_width, rect_height)

# Trapezium sketch: Drawn on side face (long edge of rectangle), with smaller base attached
# First, compute the Y position of the long edge (since rectangle is centered at origin)
y_attach = rect_width / 2
# Place trapezium so its bottom (shorter base) coincides with the top face of the rectangle, attached to the front long edge
z_base_top = rect_height / 2

# Points for the trapezium profile (drawn in the XZ plane)
# Attach the small base to the bottom (z=rect_height/2)
x_center = 0
x0 = -trap_short_base / 2
x1 = trap_short_base / 2
x2 = trap_long_base / 2
x3 = -trap_long_base / 2
z0 = z_base_top
z1 = z_base_top
z2 = z_base_top + trap_height
z3 = z_base_top + trap_height
trap_points = [
    (x0, z0), # left of short base (attached)
    (x1, z1), # right of short base (attached)
    (x2, z2), # right of long base
    (x3, z3)  # left of long base
]
# Extrude direction: along Y (width)
trapezium = (
    cq.Workplane("XZ", origin=(0, y_attach, 0))
    .polyline(trap_points)
    .close()
    .extrude(extrude_depth)
)

# Combine base and trapezium
result = base.union(trapezium)

result.val().exportStl("MCTS_with_CoT.stl")