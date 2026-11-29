import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# The upper block is aligned at one end (at -Y of the base)
# Its center along Y is shifted from base center by -(base_width/2 - upper_width/2)
y_offset = -(base_width/2 - upper_width/2)

# Start with the base block at the origin
model = cq.Workplane("XY").box(base_length, base_width, base_height)

# Add the upper block on top, at the -Y end
model = model.faces(">Z").workplane().transformed(offset=(0, y_offset, 0)).box(upper_length, upper_width, upper_height)

# Drill the hole through the center of the upper block, passing through both blocks
# The center of the upper block, in Y: y_offset
# The hole needs to pass through both blocks: total height = base_height + upper_height
model = model.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, base_height + upper_height)

# Shift the entire model so its geometric center is at the origin
bb = model.val().BoundingBox()
center_x = (bb.xmax + bb.xmin)/2
center_y = (bb.ymax + bb.ymin)/2
center_z = (bb.zmax + bb.zmin)/2
result = model.translate((-center_x, -center_y, -center_z))

result.val().exportStl("MCTS_with_Const.stl")
