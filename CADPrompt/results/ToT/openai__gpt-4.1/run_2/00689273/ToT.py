import cadquery as cq

# Parameters
diameter = 0.651607  # Cylinder diameter
width = 0.325804     # Cylinder height (width)

block_width = 0.201998    # Block width (narrow)
block_height = 0.065161   # Block height (very short)
block_length = 0.839006   # Block length (longer than cylinder)

# Create base cylinder (lying flat, Z is height)
whistle = cq.Workplane("XY").circle(diameter/2).extrude(width)

# Calculate block placement
cylinder_top_z = width  # Top surface of the cylinder at z = width
block_z = cylinder_top_z + block_height/2 + 0.01  # Slightly above top
block_x = 0  # Centered on X
block_y = 0  # Centered on Y

# The block should extend outwards from the curved surface, so we attach its short face to the cylinder, centered on top
# We'll move the block so its bottom is just above the top of the cylinder
block = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_height, centered=(True, True, True))
    .translate((0, 0, block_z))
)

# Combine the cylinder and the block
result = whistle.union(block)

# Export
result.val().exportStl("ToT.stl")