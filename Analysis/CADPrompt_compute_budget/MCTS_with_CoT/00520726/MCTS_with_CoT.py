import cadquery as cq
# Step 1: Create the main rectangular block
block_length = 0.5
block_width = 0.5
block_height = 0.633333
result = cq.Workplane("XY").box(block_length, block_width, block_height)
# Step 2: Add the centered cylinder on top
cyl_diameter = 0.316667
cyl_height = 0.116667
result = result.faces(">Z").workplane(centerOption="CenterOfMass").circle(cyl_diameter/2).extrude(cyl_height)
# Step 3: Cut the centered cavity from the bottom, leaving a 0.05 unit wall
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
bottom_wall = 0.05
# The cavity is recessed 0.05 units from the bottom, so cavity cut starts at z = -(block_height/2) + (cavity_depth/2) + bottom_wall
cavity_z_offset = -(block_height/2) + (cavity_depth/2) + bottom_wall
cavity = cq.Workplane("XY").transformed(offset=(0,0,cavity_z_offset)).box(cavity_length, cavity_width, cavity_depth)
result = result.cut(cavity)
# Step 4: Translate the entire model so the base of the block aligns with the ground plane
# After the above, the block is centered on z=0, so its base is at -block_height/2. Move up by (block_height/2)
result = result.translate((0,0,block_height/2))
# Export the final model
result.val().exportStl("MCTS_with_CoT.stl")