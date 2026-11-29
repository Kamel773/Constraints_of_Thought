import cadquery as cq

# Step 1: Create the main body of the whistle as a short, wide cylinder
cyl_diameter = 0.651607
cyl_height = 0.325804
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Step 2: Define the rectangular block (mouthpiece/extension)
block_width = 0.201998   # along X
block_height = 0.065161  # along Z
block_length = 0.839006  # along Y
block = (
    cq.Workplane("XY")
    .box(block_width, block_length, block_height, combine=False)
)

# Step 3: Position the block
# Center width (X), length (Y), and place on top of the cylinder
# The block needs to be centered in X, its Y-origin at the center of the cylinder, and raised above the cylinder
# The block's bottom face is slightly above the cylinder's top face (offset > 0)

offset_above = 0.01  # Small positive offset above cylinder's top face (adjust as needed)
cyl_top_z = cyl_height
block_bottom_z = cyl_top_z + offset_above

# Since CadQuery places box center at (0,0,0), we need to translate so that:
# - X: centered
# - Y: block starts at the cylinder's center and extends along +Y
#   - So move by block_length/2 along +Y to start at cylinder's center
# - Z: block's bottom at 'block_bottom_z' => box's center is block_bottom_z + block_height/2
block_pos_x = 0
block_pos_y = block_length/2
block_pos_z = block_bottom_z + block_height/2

block = block.translate((block_pos_x, block_pos_y, block_pos_z))

# Step 5: Union the block and cylinder
whistle = cylinder.union(block)

# Export the result as STL
whistle.val().exportStl("Const.stl")