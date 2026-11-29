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
# Position upper block: it sits at one end along Y, aligned along X
upper_y_offset = (base_width - upper_width) / 2  # aligns upper block to one end (positive Y direction)
upper_z_offset = base_height / 2 + upper_height / 2  # sits on top of base
upper = (
    cq.Workplane('XY')
    .transformed(offset=(0, (base_width/2 - upper_width/2), upper_z_offset))
    .box(upper_length, upper_width, upper_height)
)
# Combine base and upper
result = base.union(upper)
# Hole position: centered on upper block
hole_center_y = (base_width/2 - upper_width/2)  # same as upper_y_offset
hole_depth = base_height + upper_height  # ensure hole passes through both
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0, hole_center_y).hole(hole_diameter, depth=hole_depth)
# Move geometric center to origin
bbox = result.val().BoundingBox()
center_x = (bbox.xmin + bbox.xmax) / 2
center_y = (bbox.ymin + bbox.ymax) / 2
center_z = (bbox.zmin + bbox.zmax) / 2
result = result.translate((-center_x, -center_y, -center_z))
result.val().exportStl("MCTS_with_Const.stl")