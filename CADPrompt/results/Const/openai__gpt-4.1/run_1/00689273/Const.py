import cadquery as cq

# Parameters from description
cyl_diameter = 0.651607
cyl_height = 0.325804
block_width = 0.201998  # X axis (narrow)
block_height = 0.065161 # Z axis (very short)
block_length = 0.839006 # Y axis (longer than cylinder diameter)

# Small margin to raise block above cylinder top
margin = 0.01 * block_height  # e.g., 1% of block height

# Step 1: Create main body (short, wide cylinder)
cylinder = (
    cq.Workplane("XY")
      .circle(cyl_diameter / 2)
      .extrude(cyl_height)
)

# Step 2: Create block (rectangular bar)
block = (
    cq.Workplane("XY")
      .box(block_width, block_length, block_height, centered=(True, True, False))
)
# Block is created with its bottom face at Z=0

# Compute translation for block placement
# Place block so that its bottom is just above cylinder's top
block_z = cyl_height + margin
# Center block along X (width) and Y (length)
block_x = 0  # Centered on X
block_y = 0  # Centered on Y -- aligns with cylinder axis

# Step 5: The block should extrude from the top, center sector of the cylinder (Y axis), i.e., block is aligned along Y, centered
# No rotation needed as block_length is along Y, matching the desired orientation

# Step 3 & 4: Combine all positioning - translate block into place
block = block.translate((block_x, block_y, block_z))

# Step 5: Union block to cylinder
whistle = cylinder.union(block)

# Export the result
whistle.val().exportStl("Const.stl")