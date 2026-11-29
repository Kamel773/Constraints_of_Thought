import cadquery as cq

# Dimensions
cyl_diameter = 0.651607  # Diameter of the main cylinder
cyl_width = 0.325804     # Width (height along Z) of the main cylinder
block_width = 0.201998   # Width (Y) of rectangular block
block_length = 0.839006  # Length (X) of rectangular block (longer than cyl diameter)
block_height = 0.065161  # Height (Z) of rectangular block (very short)

# 1. Create the main cylindrical body
whistle = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_width)
)

# 2. Create the rectangular block
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width, centered=True)
    .extrude(block_height)
)

# 3. Align and position the block
# - Center the block along the diameter of the cylinder (X and Y)
# - Place the block so its bottom is slightly above the top of the cylinder
#   We'll use a small margin to "raise" it for clarity
raise_margin = 0.01 * block_height  # Slightly above the cylinder (1% of block height)

# The top of the cylinder is at Z = cyl_width
# Place the bottom of the block at cyl_width + raise_margin
block_z = cyl_width + raise_margin

# No X or Y translation needed; both are centered
block = block.translate((0, 0, block_z))

# 4. Combine the cylinder and block
whistle = whistle.union(block)

# 5. Export to STL
whistle.val().exportStl("MCTS.stl")