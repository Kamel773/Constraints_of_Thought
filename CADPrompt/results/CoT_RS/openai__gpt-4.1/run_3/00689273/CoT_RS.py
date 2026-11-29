import cadquery as cq

# Parameters
d_cyl = 0.651607  # Cylinder diameter
h_cyl = 0.325804  # Cylinder height
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006
# Slight vertical margin to raise the block above the cylinder's surface
vertical_margin = 0.01 * h_cyl

# Create the main cylinder (the body of the whistle)
whistle = cq.Workplane("XY").circle(d_cyl/2).extrude(h_cyl)

# Calculate block placement:
# The block is to be centered on the top (XY), and extrude from the cylinder's curved surface
# To do this, we'll position the block so that its center aligns with the cylinder's center in X,
# and sits along the Y+ direction, flush with the cylinder's outer wall.

# The block's bottom face should be slightly above the top surface of the cylinder
# So its Z base is h_cyl + vertical_margin
# The block's Y position (from center) is: (d_cyl/2) + (block_length/2)
block_center_y = (d_cyl / 2) + (block_length / 2)
block_center_z = h_cyl + (block_height / 2) + vertical_margin

# Add the rectangular block (the 'mouthpiece' or 'extension')
whistle = (
    whistle.union(
        cq.Workplane("XY")
        .center(0, block_center_y)
        .transformed(offset=(0, 0, block_center_z))
        .box(block_width, block_length, block_height, centered=(True, True, True))
    )
)

# Export as STL
whistle.val().exportStl("CoT_RS.stl")