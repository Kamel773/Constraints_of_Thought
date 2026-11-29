import cadquery as cq
# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Create base
base = cq.Workplane('XY').box(base_length, base_width, base_height)

# Position upper block: it sits at one end along +Y, aligned along X
# The upper block's bottom face is flush with base top (+Z)
# Its back edge is flush with base's back edge (along +Y)
upper_y = (base_width/2) - (upper_width/2)  # shift along Y so upper's back is aligned with base's back
upper_z = (base_height/2) + (upper_height/2)  # on top of base
upper = (
    cq.Workplane('XY')
    .transformed(offset=(0, upper_y, upper_z))
    .box(upper_length, upper_width, upper_height)
)

# Combine base and upper
result = base.union(upper)

# Hole: through the center of the upper block, passing through both blocks
# The center of the upper block in XY is at (0, upper_y)
# Start hole from the top face (global Z = base_height + upper_height/2)
hole_depth = base_height + upper_height + 0.01  # add a little extra to ensure through
hole_start_z = (base_height + upper_height)/2  # the center Z of the whole object top face
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, upper_y)
    .hole(hole_diameter, depth=hole_depth)
)

# Move geometric center to origin
bbox = result.val().BoundingBox()
center_x = (bbox.xmin + bbox.xmax) / 2
center_y = (bbox.ymin + bbox.ymax) / 2
center_z = (bbox.zmin + bbox.zmax) / 2
result = result.translate((-center_x, -center_y, -center_z))

result.val().exportStl("MCTS_with_Const.stl")
