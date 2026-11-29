import cadquery as cq

# Parameters
d_cyl = 0.651607  # Diameter of the cylinder
w_cyl = 0.325804  # Height (width) of the cylinder
w_block = 0.201998  # Width of the rectangular block
h_block = 0.065161  # Height of the rectangular block
l_block = 0.839006  # Length of the rectangular block

# Create the main cylinder (the whistle body)
cyl = cq.Workplane("XY").circle(d_cyl/2).extrude(w_cyl)

# Calculate placement for the block
# Place the block so that it is centered on the cylinder's top surface
# and extrudes outwards from the side (like the mouthpiece of a whistle)
# The block's length is oriented along the Y axis, so it sticks out from the cylinder

# The block should be centered along X, and along Y it should start at the edge of the cylinder and extend outwards
block_x = 0  # Centered on X
block_y = (d_cyl/2) + (l_block/2)  # Start at cylinder edge, extend out
block_z = w_cyl + (h_block/2) + 0.01  # Slightly above the cylinder top (margin = 0.01)

# Create the rectangular block (mouthpiece)
block = (
    cq.Workplane("XY")
    .box(w_block, l_block, h_block)
    .translate((block_x, block_y, block_z))
)

# Combine cylinder and block
whistle = cyl.union(block)

# Export to STL
whistle.val().exportStl("CoT.stl")
