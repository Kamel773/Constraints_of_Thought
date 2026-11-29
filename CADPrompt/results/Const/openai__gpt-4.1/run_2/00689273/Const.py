import cadquery as cq

# Parameters
cyl_diameter = 0.651607
cyl_height = 0.325804
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006
margin = 0.01  # small margin to slightly raise the block above the cylinder

# Step 1: Create the main body (short, wide cylinder)
cylinder = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

# Step 2: Create the rectangular block (mouthpiece)
block = cq.Workplane("XY").box(block_length, block_width, block_height)

# Step 3: Align block so its width is centered on the X axis and length is along X (default)
# Step 4 and 5: Position block so its bottom is above the cylinder's top, inner edge flush with cylinder's outer curved surface, extruding outward
#
# The cylinder's top surface is at z = cyl_height
# The block's bottom should be at z = cyl_height + margin
# The block's center z is at (block_height/2) above its bottom
block_z = cyl_height + margin + block_height / 2

# For radial alignment:
# The block's inner edge (along +X) should be flush with the cylinder's outer surface at x = cyl_diameter/2
# The block extends outward in +X, so its inner edge must be at x = cyl_diameter/2
# The block's center x is at x = (cyl_diameter/2) + (block_length/2)
block_x = (cyl_diameter/2) + (block_length/2)
block_y = 0  # centered along Y

# Position the block
block = block.translate((block_x, block_y, block_z))

# Combine cylinder and block
result = cylinder.union(block)

# Export
result.val().exportStl("Const.stl")