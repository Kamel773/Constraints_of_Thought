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

# Create the main block
block = cq.Workplane('XY').box(block_length, block_width, block_height, centered=(True, True, False))

# Add the cylinder on top, centered
cyl = (
    cq.Workplane('XY')
    .center(0,0)
    .workplane(offset=block_height)
    .circle(cyl_radius)
    .extrude(cyl_height)
)
model = block.union(cyl)

# Create the cavity as a box, then cut it out from the bottom, centered
cavity = (
    cq.Workplane('XY')
    .center(0,0)
    .workplane(offset=cavity_recess)
    .box(cavity_length, cavity_width, cavity_depth, centered=(True, True, False))
)
# Subtract the cavity from the block+top cylinder
model = model.cut(cavity)

# Translate the model so that the base of the rectangle aligns with the ground plane (z=0)
# The block was already built from z=0 upward, so no translation is needed

# Export
model.val().exportStl('ToT.stl')