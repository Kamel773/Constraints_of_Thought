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
cavity_recess = 0.05  # Recess from bottom

# Build main block centered at origin
block = cq.Workplane("XY").box(block_length, block_width, block_height)

# Add cylinder on top, centered
model = block.faces(">Z").workplane(centerOption="CenterOfBoundBox").circle(cyl_diameter/2).extrude(cyl_height)

# Cut the cavity from the bottom: its bottom should be cavity_recess above the block's bottom
# So, the top of the cut is at (block_height/2 - cavity_recess)
# We need to cut downward (negative direction) by cavity_depth, starting from that position
cavity_top_from_center = -block_height/2 + cavity_depth + cavity_recess  # relative to center, not needed in CadQuery's extrude-from-face
model = model.faces("-Z").workplane(centerOption="CenterOfBoundBox").rect(cavity_length, cavity_width).transformed(offset=(0,0,cavity_recess)).extrude(-cavity_depth)

# The block's base (before translation) is at z = -block_height/2
# After adding the cylinder, the lowest point is still the bottom of the block
# Move the model upward so that the bottom aligns to Z=0
result = model.translate((0, 0, block_height/2))

result.val().exportStl("MCTS_with_Const.stl")
