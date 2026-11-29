import cadquery as cq

# Dimensions
cyl_diameter = 0.651607
cyl_height = 0.325804
block_length = 0.839006
block_width = 0.201998
block_height = 0.065161

# Create the main cylinder (whistle body)
whistle = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

# Positioning the block:
# Centered along X
# Centered on Y (aligned with cylinder)
# Raised slightly above top (let's raise by 0.01 units above the cylinder)
block_pos_z = cyl_height + 0.01 + block_height/2

# The block protrudes along X, centered on the cylinder's top
# Since the block is longer than the diameter, it will extend beyond both sides
block = (
    cq.Workplane("XY")
      .center(0, 0)
      .rect(block_length, block_width)
      .extrude(block_height)
      .translate((0, 0, block_pos_z))
)

# Combine cylinder and block
result = whistle.union(block)

# Save as STL
result.val().exportStl("CoT_RS.stl")