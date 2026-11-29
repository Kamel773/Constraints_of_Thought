import cadquery as cq

# The original checker FAIL is real: box() expects (length, width, height), but the cylinder was added to the wrong face, causing the top face to become the cylinder, not the block's top. The original code extruded the cylinder from the top face, which becomes the top face, and thus the bounding box reflects the cylinder size, not the block. To fix: extrude cylinder upward from the top face without merging its face into the main shape. Also, the translation at the end should be down_shift = block_height / 2, but after the cylinder, the block's base is at -block_height/2, so this is correct if the block is at the center.

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333
cyl_diameter = 0.316667
cyl_height = 0.116667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05

# Create the main rectangular block, centered at (0,0,0)
block = cq.Workplane("XY").box(block_length, block_width, block_height)

# Add the centered cylinder on top (cylinder base on top of block)
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=block_height/2)
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

# Combine block and cylinder
result = block.union(cylinder)

# Hollow out the cavity from the bottom, recessed by 0.05 units
# The bottom face of the block is at z = -block_height/2
# The cavity's center should be at: z = -block_height/2 + cavity_depth/2 + cavity_recess
cavity_z = -block_height/2 + cavity_depth/2 + cavity_recess
cavity = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=cavity_z)
    .box(cavity_length, cavity_width, cavity_depth)
)

# Cut the cavity from the result
result = result.cut(cavity)

# Move the entire model so the base of the rectangle is at Z=0
# After creation, the block's base is at -block_height/2, so shift up by block_height/2
result = result.translate((0, 0, block_height/2))

result.val().exportStl("MCTS_with_Const.stl")
