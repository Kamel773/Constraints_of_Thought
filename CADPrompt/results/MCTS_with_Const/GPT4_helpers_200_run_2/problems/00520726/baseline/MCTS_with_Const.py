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

# 1. Create the rectangular block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# 2. Add the cylinder centered on the top face
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").circle(cyl_diameter/2).extrude(cyl_height)

# 3. Cut the rectangular cavity from the bottom, leaving a 0.05 unit bottom thickness
# The cavity starts at Z = -block_height/2 + cavity_depth + cavity_recess and extends up to Z = -block_height/2 + cavity_recess
cavity_top = -block_height/2 + cavity_recess
cavity_bottom = cavity_top + cavity_depth
result = result.faces("-Z").workplane(centerOption="CenterOfBoundBox").center(0,0).rect(cavity_length, cavity_width).extrude(-cavity_depth)

# 4. Move the model so that the base of the rectangle sits on the ground plane (Z=0)
z_shift = block_height/2
result = result.translate((0, 0, z_shift))

result.val().exportStl("MCTS_with_Const.stl")