import cadquery as cq

# Block dimensions
length = 0.47368
width = 0.31579
height = 0.75

# Hole (cylinder) dimensions and positioning
dia = 0.196206
hole_radius = dia/2
# The circular hole's top is 0.146132 units below the top surface
hole_top_offset = 0.146132
# The hole must cut through the block, starting from (top - hole_top_offset)

# Slit parameters
slit_width = 0.007895
slit_depth = 0.196132  # Depth from top surface downward

# Create the base block
block = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Calculate the Z location for the top of the hole (relative to the bottom of the block)
hole_top_z = height - hole_top_offset
# The cylinder will extend downward from here through the block
hole_length = height  # Ensure it passes through

# Cut the circular hole
block = (
    block.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .transformed(offset=(0, 0, -hole_top_offset))
    .hole(dia, depth=height)  # Negative extrusion from the offset
)

# Create the slit: it starts at the top face, aligned with the center of the hole, and extends to the nearest short edge
# The block is centered at origin, so short edges are at y = +/- width/2
# We'll draw a rectangle for the slit, aligned with the Y axis and centered on X=0, at the top face
# The slit rectangle starts at the hole's center and extends to y = +width/2
slit_start_y = 0  # Center of the block
slit_end_y = width/2  # Nearest short edge in +Y direction
# The slit should start at (0,0) and end at (0, slit_end_y)
# The rectangle's center is at X=0, Y=(slit_end_y + 0)/2 = slit_end_y/2
slit_center_y = slit_end_y/2

# Extrude the slit downward from the top surface
block = (
    block.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, slit_center_y)
    .rect(slit_width, slit_end_y, centered=(True, False))
    .cutBlind(-slit_depth)
)

# Export the result as STL
block.val().exportStl("MCTS.stl")