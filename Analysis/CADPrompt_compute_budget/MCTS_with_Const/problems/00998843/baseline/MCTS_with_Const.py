import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Initial base at origin
part = cq.Workplane('XY').box(base_length, base_width, base_height)

# Calculate offset for upper block to align at one end (along width)
# The upper block is aligned at one edge of the base along Y
upper_offset_y = (base_width/2) - (upper_width/2)
# Place upper block atop the base
part = part.faces('>Z').workplane().transformed(offset=(0, -upper_offset_y, 0)).rect(upper_length, upper_width).extrude(upper_height)

# Center of the upper block (in model coordinates):
# X: 0 (centered), Y: (base_width/2) - (upper_width/2) - (base_width/2) + (upper_width/2) = 0
# So center of upper block is at (0, (base_width/2)-(upper_width/2), base_height + upper_height/2)

# Hole goes through both blocks, centered on upper block
hole_depth = base_height + upper_height
part = part.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, depth=hole_depth)

# Compute the overall bounding box center
bb = part.val().BoundingBox()
center_x = (bb.xmin + bb.xmax) / 2
center_y = (bb.ymin + bb.ymax) / 2
center_z = (bb.zmin + bb.zmax) / 2

# Move model so its geometric center aligns with the origin
part = part.translate((-center_x, -center_y, -center_z))

result = part
result.val().exportStl("MCTS_with_Const.stl")