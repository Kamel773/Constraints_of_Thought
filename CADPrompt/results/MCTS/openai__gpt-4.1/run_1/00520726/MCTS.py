import cadquery as cq

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333

cyl_diameter = 0.316667
cyl_height = 0.116667

cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # Distance from bottom surface to floor of cavity

# 1. Create the main rectangular block
block = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_height, centered=(True, True, False))
)

# 2. Add the top cylinder, centered on the top face
block = (
    block
    .faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# 3. Hollow out a cavity from the bottom, centered, with recess
# The cavity starts cavity_recess above the bottom of the block
# Make a separate solid for the cavity
cavity = (
    cq.Workplane("XY")
    .center(0,0)
    .rect(cavity_length, cavity_width)
    .extrude(cavity_depth)
    .translate((0, 0, cavity_recess))
)

# Cut the cavity solid from the block
final = block.cut(cavity)

# Export as STL
final.val().exportStl("MCTS.stl")