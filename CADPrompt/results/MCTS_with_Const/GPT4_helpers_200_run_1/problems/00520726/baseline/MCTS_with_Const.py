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

# Create the main rectangular block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Add the centered cylinder on top
result = result.faces("+Z").workplane(centerOption="CenterOfMass").circle(cyl_diameter/2).extrude(cyl_height)

# Hollow out the cavity from the bottom, recessed by 0.05 units
cavity_z_offset = -block_height/2 + cavity_depth/2 + cavity_recess
result = result.faces("-Z").workplane(centerOption="CenterOfMass").center(0, 0).transformed(offset=(0, 0, cavity_z_offset)).box(cavity_length, cavity_width, cavity_depth, combine="cut")

# Move the entire model so the base of the rectangle is at Z=0
down_shift = block_height/2
result = result.translate((0, 0, down_shift))

result.val().exportStl("MCTS_with_Const.stl")