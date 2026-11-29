import cadquery as cq

# PARAMETERS
cyl_diameter = 0.651607  # Diameter of the main cylinder
cyl_height = 0.325804    # Height of the main cylinder
block_width = 0.201998   # Width of the rectangular block
block_length = 0.839006  # Length of the rectangular block (longer than cylinder diameter)
block_height = 0.065161  # Height of the block (vertical thickness)

# Create the main cylindrical body
whistle = (
    cq.Workplane('XY')
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Positioning the block:
# Centered left/right (x), centered front/back (y),
# but raised slightly above the cylinder's top face,
# so we offset the block's base a small margin above the top (z)
# Let's use a small margin, e.g., 0.01 * block_height
margin = 0.01 * block_height
block_z_offset = cyl_height + margin  # Place block just above cylinder

# The block should be centered in X and Y
block = (
    cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=block_z_offset)
    .rect(block_width, block_length, centered=True)
    .extrude(block_height)
)

# Combine the block with the cylinder
result = whistle.union(block)

# Export as STL
result.val().exportStl("MCTS.stl")