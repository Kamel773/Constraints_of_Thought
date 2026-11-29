import cadquery as cq

# Dimensions from description
cyl_diam = 0.651607
cyl_height = 0.325804
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006

# Create the main short, wide cylinder
whistle = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height)

# Calculate block position:
# Block should be centered on top of the cylinder and slightly raised.
# Block 'width' is along X, 'length' along Y, 'height' along Z.

# The top surface of the cylinder is at Z = cyl_height
# Let's raise the block so its bottom is just above the cylinder (a tiny margin)
raise_margin = 0.01 * block_height  # a small margin above the cylinder
block_z = cyl_height + raise_margin

# Center the block in X
block_x = 0

# Center the block in Y, but optionally offset forward if desired.
block_y = 0

# Construct the rectangular block
block = (
    cq.Workplane("XY")
    .box(block_width, block_length, block_height)
    .translate((block_x, block_y, block_z + block_height/2))  # move so bottom sits on top of cylinder
)

# Combine the two parts
result = whistle.union(block)

# Export as STL
result.val().exportStl("CoT.stl")