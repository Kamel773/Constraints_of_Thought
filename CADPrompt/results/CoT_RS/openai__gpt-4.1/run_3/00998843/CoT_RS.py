import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Start by making the base rectangle, centered at (0,0)
model = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# The top surface Z coordinate
base_top_z = base_height

# The position for the upper block: aligned at one end (let's use positive Y edge)
# Compute Y shift so the upper block's lower edge aligns with the base's positive Y edge
# Base top face Y center = 0, so positive Y edge is at +base_width/2
# Upper block is centered in X, but shifted in Y: its center is at (0, base_width/2 - upper_width/2)
upper_block_center_y = (base_width / 2) - (upper_width / 2)

model = (
    model
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, upper_block_center_y, 0))
    .box(upper_length, upper_width, upper_height, centered=(True, True, False))
)

# The hole passes through both blocks, so depth = base_height + upper_height
hole_depth = base_height + upper_height

# The center of the upper block (in Y): (0, upper_block_center_y, ...)
# Place hole at (0, upper_block_center_y, 0), starting from the top face of the upper block
hole_start_z = base_top_z + upper_height

model = (
    model
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diameter, hole_depth)
)

# Now find the bounding box and move the model so its geometric center is at the origin
bbox = model.val().BoundingBox()
x_shift = -(bbox.xmin + bbox.xmax) / 2
y_shift = -(bbox.ymin + bbox.ymax) / 2
z_shift = -(bbox.zmin + bbox.zmax) / 2

model = model.translate((x_shift, y_shift, z_shift))

# Export as STL
model.val().exportStl("CoT_RS.stl")