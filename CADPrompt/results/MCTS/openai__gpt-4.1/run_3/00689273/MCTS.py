import cadquery as cq

# Parameters
diam_cyl = 0.651607  # Diameter of cylinder
thick_cyl = 0.325804  # Height/thickness of cylinder
rect_width = 0.201998  # Width of mouthpiece block
rect_length = 0.839006  # Length of mouthpiece block
rect_height = 0.065161  # Height of mouthpiece block

# 1. Create the main body: cylinder
whistle = (
    cq.Workplane("XY")
    .circle(diam_cyl/2)
    .extrude(thick_cyl)
)

# 2. Create the mouthpiece block (rectangle extruded)
# The block is to be centered on the top face of the cylinder, and slightly raised
# Let's define the raise amount as a small margin, e.g., 0.01 * thick_cyl
raise_amt = 0.01 * thick_cyl

# The block will be placed so that its width is centered on X, its length is centered on Y
# Position the block so its bottom face is just above the cylinder's top face, with 'raise_amt' margin
block = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rect_width, rect_length)
    .extrude(rect_height)
)

# 3. Position the block on the cylinder's top face, centered, and slightly raised
# The cylinder's top face is at Z = thick_cyl
# The block's bottom should be at Z = thick_cyl + raise_amt
# So move the block by (thick_cyl + raise_amt) along Z
block = block.translate((0, 0, thick_cyl + raise_amt))

# 4. Combine the block with the main body
whistle = whistle.union(block)

# 5. Export to STL
whistle.val().exportStl("MCTS.stl")