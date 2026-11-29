import cadquery as cq

# Parameters
defs = {
    'block_length': 0.47368,    # X direction
    'block_width': 0.31579,     # Y direction
    'block_height': 0.75,       # Z direction
    'hole_diameter': 0.196206,
    'hole_radius': 0.196206 / 2,
    'hole_top_offset': 0.146132,  # distance from block top to hole top
    'slit_width': 0.007895,
    'slit_depth': 0.196132
}

# Step 1: Create the main block
result = (
    cq.Workplane("XY")
    .box(defs['block_length'], defs['block_width'], defs['block_height'], centered=(True, True, False))
)

# Step 2: Cut the circular hole
# The hole is positioned at the center of the top face,
# and its top is offset 0.146132 units below the block's top surface.
# So the cylinder's extrusion starts at (block_height - hole_top_offset)
# and goes downward enough to pass through the block (we can over-extrude to be sure).
hole_cyl_height = defs['block_height']  # more than enough to pass through
hole_cyl_top_z = defs['block_height'] - defs['hole_top_offset']
hole_cyl_start_z = hole_cyl_top_z
hole_cyl_end_z = hole_cyl_top_z - hole_cyl_height

result = (
    result
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, 0, -defs['hole_top_offset']))
    .hole(defs['hole_diameter'], depth=defs['block_height'])
)

# Step 3: Create the slit from the top of the hole to the nearest short edge (Y direction)
# The slit is a thin rectangle extending from the top edge of the hole (on the top face)
# towards the nearest short edge (along Y direction), centered in X.
# The slit starts at the top surface (Z = block_height), and cuts down to a depth slit_depth.
# Compute the required Y positions:

# Y of center: 0
# Y of hole edge toward the closest short edge:
hole_edge_y = defs['hole_radius']
# The two short edges are at Y = +block_width/2 and Y = -block_width/2
# The nearest short edge is at +block_width/2 (positive Y)
short_edge_y = defs['block_width']/2
# The slit extends from hole_edge_y (outer edge of hole) to short_edge_y
slit_length = short_edge_y - hole_edge_y
# The slit is centered in X
slit_center_x = 0
# The slit is placed so that its inner edge aligns with the hole's outer edge, and its outer edge with the block's edge
slit_center_y = (short_edge_y + hole_edge_y) / 2

# For cutting, create a rectangle profile on the top face, then extrude down
result = (
    result
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(slit_center_x, slit_center_y)
    .rect(slit_length, defs['slit_width'], centered=(True, True))
    .cutBlind(-defs['slit_depth'])
)

# Export STL
result.val().exportStl("MCTS.stl")