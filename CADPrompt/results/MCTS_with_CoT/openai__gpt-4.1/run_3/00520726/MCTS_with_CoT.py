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

# 2. Add the centered cylinder on the top face
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").circle(cyl_diameter/2).extrude(cyl_height)

# 3. Cut the centered cavity from the bottom face, recessed 0.05 units from base
cavity_z_offset = -block_height/2 + cavity_depth/2 + cavity_recess
cavity = cq.Workplane("XY").box(cavity_length, cavity_width, cavity_depth).translate((0, 0, cavity_z_offset))
result = result.cut(cavity)

# 4. Translate model so that the base of the rectangle aligns with Z=0
z_shift = block_height/2
result = result.translate((0, 0, z_shift))

result.val().exportStl("MCTS_with_CoT.stl")