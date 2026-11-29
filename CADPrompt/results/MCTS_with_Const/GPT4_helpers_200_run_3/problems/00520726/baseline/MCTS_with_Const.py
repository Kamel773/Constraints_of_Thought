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

# Create the main rectangular block
model = cq.Workplane("XY").box(block_length, block_width, block_height)

# Add the cylinder on top, centered
model = model.faces(">Z").workplane(centerOption="CenterOfBoundBox").circle(cyl_diameter / 2).extrude(cyl_height)

# Cut the cavity from the bottom so that its bottom is cavity_recess above the block's bottom
cavity_top_offset = -block_height / 2 + cavity_depth + cavity_recess  # Z offset of the top of the cavity relative to model origin
model = model.faces("-Z").workplane(centerOption="CenterOfBoundBox").rect(cavity_length, cavity_width).extrude(-cavity_depth)

# Move the model so that the base of the rectangle aligns with Z=0
down_shift = block_height / 2
result = model.translate((0, 0, down_shift))

result.val().exportStl("MCTS_with_Const.stl")