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
cavity_recess = 0.05

# Create the main rectangular block (centered at origin)
model = cq.Workplane("XY").box(block_length, block_width, block_height)

# Add the cylinder on top, centered
model = model.faces(">Z").workplane(centerOption="CenterOfBoundBox").circle(cyl_diameter / 2).extrude(cyl_height)

# Cut the cavity from the bottom, centered, with bottom recessed by cavity_recess
# The top of the cavity is at (-(block_height/2) + cavity_depth + cavity_recess) from the box origin,
# so extrude in -Z from the bottom face
model = model.faces("-Z").workplane(centerOption="CenterOfBoundBox").rect(cavity_length, cavity_width).transformed(offset=(0,0,-cavity_recess)).extrude(-cavity_depth)

# Move the model so that the base of the rectangle aligns with Z=0
# The box is centered at Z=0, so the bottom is at -block_height/2
# After adding the cylinder at the top, the base is still at -block_height/2
# So translate up by block_height/2 to set base at Z=0
result = model.translate((0, 0, block_height / 2))

result.val().exportStl("MCTS_with_Const.stl")
