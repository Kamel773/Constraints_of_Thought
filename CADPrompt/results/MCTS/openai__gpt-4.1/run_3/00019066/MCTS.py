import cadquery as cq

# Base rectangle dimensions
length = 0.345          # along X
width = 0.0024          # along Y
thickness = 0.001       # extrude in Z (small thickness)

# Rod dimensions
rod_x = 0.00375         # along X (rod width)
rod_y = 0.0075          # along Y (rod depth)
rod_height = 3 * length # along Z (rod height)

# Start with base rectangle
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Position rod at one corner (let's use the lower-left corner of the base)
# The base's lower-left corner is at (-length/2, -width/2, 0)
# The rod's cross-section will be centered at (
#     -length/2 + rod_x/2, -width/2 + rod_y/2, thickness
# )
rod = (
    cq.Workplane("XY")
    .workplane(offset=thickness)
    .transformed(offset=(
        -length/2 + rod_x/2,
        -width/2 + rod_y/2,
        0
    ))
    .rect(rod_x, rod_y)
    .extrude(rod_height)
)

# Combine base and rod
result = base.union(rod)

# Export as STL
result.val().exportStl("MCTS.stl")