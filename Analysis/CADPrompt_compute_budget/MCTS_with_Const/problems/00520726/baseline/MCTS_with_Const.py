import cadquery as cq

# Dimensions
block_length = 0.5
block_width = 0.5
block_height = 0.633333
cyl_height = 0.116667
cyl_diam = 0.316667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05

# Create main block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Add cylinder centered on top
result = result.faces(">Z").workplane(centerOption="CenterOfMass").circle(cyl_diam/2).extrude(cyl_height)

# Hollow out bottom cavity
# The cavity must be recessed from the bottom by 0.05 units
cavity_z_offset = -block_height/2 + cavity_depth/2 + cavity_recess
result = result.cut(
    cq.Workplane("XY").transformed(offset=(0, 0, cavity_z_offset)).box(cavity_length, cavity_width, cavity_depth)
)

# Translate so base is at Z=0 (ground plane)
result = result.translate((0, 0, block_height/2))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")