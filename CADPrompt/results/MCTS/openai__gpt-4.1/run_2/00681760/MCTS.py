import cadquery as cq

# Rectangle base dimensions
length = 0.525
width = 0.75
height = 0.1125

# Trapezium parameters
trapezium_long_base = length
trapezium_short_base = 0.3
trapezium_height = height
trapezium_extrude = width

# 1. Create the rectangular block base
block = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height)
)

# 2. Create the isosceles trapezium sketch
# The trapezium is to be positioned with its shorter base flush against one of the long edges of the rectangle
# Let's choose the +X edge (length/2), and center the trapezium along Y

def make_trapezium_sketch(wp, origin_x, origin_y):
    # Vertices: start at (origin_x, origin_y)
    # Short base at bottom, long base at top
    p1 = (origin_x, origin_y)  # lower left (short base)
    p2 = (origin_x + trapezium_short_base, origin_y)  # lower right (short base)
    # Offset for long base
    offset = (trapezium_long_base - trapezium_short_base) / 2
    p3 = (origin_x + trapezium_short_base + offset, origin_y + trapezium_height)  # upper right (long base)
    p4 = (origin_x - offset, origin_y + trapezium_height)  # upper left (long base)
    return wp.polyline([p1, p2, p3, p4, p1])

# Positioning: place the short base flush with the +X edge of the rectangular block
# The block's base is centered at (0,0), so its +X edge is at x = length/2
# To center the trapezium along Y, its origin_y = -width/2
# The trapezium will be extruded in +Z (height), so we need to start the sketch on the top face of the block

# The trapezium's sketch will be on the plane z = height (top of block)
# We want the short base to exactly coincide with the edge x = length/2, from y = -trapezium_short_base/2 to y = +trapezium_short_base/2

# But our make_trapezium_sketch expects the first point (origin_x, origin_y). Let's define the short base so that it is centered along Y at the block's +X edge

trapezium_origin_x = length / 2 - trapezium_short_base
trapezium_origin_y = -trapezium_short_base / 2

trapezium = (
    cq.Workplane("XY")
    .workplane(offset=height)
    .transformed(offset=(trapezium_origin_x, 0, 0))
    .polyline([
        (0, trapezium_origin_y),
        (trapezium_short_base, trapezium_origin_y),
        (trapezium_short_base + (trapezium_long_base - trapezium_short_base)/2, trapezium_origin_y + trapezium_height),
        (-(trapezium_long_base - trapezium_short_base)/2, trapezium_origin_y + trapezium_height),
        (0, trapezium_origin_y)
    ])
    .close()
    .extrude(trapezium_extrude)
)

# The trapezium will be extruded along +Y, but since the block is centered, the extrude covers the same width as the block
# Now combine the two solids
result = block.union(trapezium)

# Export as STL
result.val().exportStl("MCTS.stl")