import cadquery as cq

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333
cyl_height = 0.116667
cyl_diameter = 0.316667
cyl_radius = cyl_diameter / 2
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05

# Step 1: Create the base block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Step 2: Add the cylinder on top, centered
result = result.faces(">Z").workplane().center(0, 0).circle(cyl_radius).extrude(cyl_height)

# Step 3: Cut out the cavity from the bottom, centered, with the bottom recessed from the base
cavity_z_offset = -block_height/2 + cavity_depth/2 + cavity_recess
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .box(cavity_length, cavity_width, cavity_depth)
    .translate((0, 0, cavity_z_offset))
)
result = result.cut(cavity)

# Step 4: Translate so that the rectangle's base is at Z=0
total_height = block_height + cyl_height
# The block's base is initially at Z = -block_height/2. To bring it to Z=0, shift up by block_height/2.
result = result.translate((0, 0, block_height/2))

result.val().exportStl("MCTS_with_CoT.stl")