import cadquery as cq

# Dimensions
d_cyl = 0.651607  # diameter of cylinder
h_cyl = 0.325804  # height/width of cylinder
block_w = 0.201998  # width of block (across the top of the cylinder)
block_h = 0.065161  # height of block
block_l = 0.839006  # length of block (protruding from cylinder side)

# Create the main cylinder (whistle body)
whistle = cq.Workplane("XY").circle(d_cyl/2).extrude(h_cyl)

# Calculate block position
# Center the block left-right (X), align Y to the tangent from the top center, raise Z slightly above the cylinder
block_x = 0  # centered
block_y = (d_cyl/2)  # start at the edge of the cylinder
overhang = (block_l - d_cyl)/2  # block overhangs both sides of cylinder
block_y_offset = block_y + overhang/2  # slightly further out, so block centers on edge
block_z = h_cyl/2 + block_h/2 + 0.01  # 0.01 unit margin above the top

# Add the rectangular block
whistle = (whistle
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, block_y_offset, block_z))
    .box(block_w, block_l, block_h, centered=(True, True, True))
)

# Export the model
whistle.val().exportStl("CoT.stl")