import cadquery as cq

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333
cyl_dia = 0.316667
cyl_height = 0.116667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05

# Step 1: Create the rectangular block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Step 2: Add the cylinder centered on the top face
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").circle(cyl_dia/2).extrude(cyl_height)

# Step 3: Cut the centered cavity from the bottom, recessed by cavity_recess
cavity_z = -block_height/2 + cavity_depth/2 + cavity_recess
cavity = cq.Workplane("XY").center(0, 0).transformed(offset=(0, 0, cavity_z)).box(cavity_length, cavity_width, cavity_depth, centered=(True, True, True))
result = result.cut(cavity)

# Step 4: Translate so the base of the rectangle aligns with Z=0 (ground plane)
translation_z = block_height/2
result = result.translate((0, 0, translation_z))

# Export the final model
result.val().exportStl("MCTS_with_CoT.stl")