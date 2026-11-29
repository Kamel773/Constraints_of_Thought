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
cavity_recess = 0.05  # bottom of cavity is this far above the block's base

# 1. Create the rectangular block
block = cq.Workplane("XY").box(block_length, block_width, block_height)

# 2. Add the cylinder on top, centered
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=block_height / 2)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)
model = block.union(cylinder)

# 3. Hollow out the cavity from the bottom, centered, bottom face recessed upward by cavity_recess
cavity_z_pos = -block_height / 2 + cavity_depth / 2 + cavity_recess
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cavity_z_pos)
    .box(cavity_length, cavity_width, cavity_depth, combine=False)
)
model = model.cut(cavity)

# 4. Translate so that the base of the rectangle sits on Z=0
offset_z = block_height / 2  # the base of the block is at -block_height/2, so move up by block_height/2
model = model.translate((0, 0, offset_z))

# 5. Export
model.val().exportStl("CoT_RS.stl")
