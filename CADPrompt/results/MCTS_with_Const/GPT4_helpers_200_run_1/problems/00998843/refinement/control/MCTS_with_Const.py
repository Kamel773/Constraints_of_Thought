import cadquery as cq
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2
# Create base
base = cq.Workplane('XY').box(base_length, base_width, base_height)
# Position upper block at one end along Y, flush at positive Y edge
upper_y_offset = (base_width/2 - upper_width/2)
upper_z_offset = base_height / 2 + upper_height / 2
upper = (
    cq.Workplane('XY')
    .transformed(offset=(0, upper_y_offset, upper_z_offset))
    .box(upper_length, upper_width, upper_height)
)
# Combine base and upper
tiered = base.union(upper)
# Hole position: centered in upper block (along X), along Y at upper block center
tiered = tiered.faces('>Z').workplane(centerOption='CenterOfMass').center(0, upper_y_offset).hole(hole_diameter, depth=base_height + upper_height)
# Move geometric center to origin
bbox = tiered.val().BoundingBox()
center_x = (bbox.xmin + bbox.xmax) / 2
center_y = (bbox.ymin + bbox.ymax) / 2
center_z = (bbox.zmin + bbox.zmax) / 2
result = tiered.translate((-center_x, -center_y, -center_z))
result.val().exportStl("MCTS_with_Const.stl")