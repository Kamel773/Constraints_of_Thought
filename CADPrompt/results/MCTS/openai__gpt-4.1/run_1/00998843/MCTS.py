import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Create the base block
model = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# The upper block sits at one end of the base, aligned in X, and offset in Y
# Calculate position for the upper block so that its long edge matches the base,
# and it sits flush at one end (in Y)
y_offset = (base_width / 2) - (upper_width / 2)

model = (
    model
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(0, -y_offset, 0))
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Drill a hole through the center of the upper block (and through both blocks)
# Find the center of the upper tier: it is at (0, base_width/2 - upper_width/2, base_height + upper_height/2)
# But since we want the entire model centered, let's compute the bounding box and shift the model accordingly

# Get bounding box before centering
bbox = model.val().BoundingBox()
center_x = (bbox.xmax + bbox.xmin)/2
center_y = (bbox.ymax + bbox.ymin)/2
center_z = (bbox.zmax + bbox.zmin)/2

# Move model so its geometric center is at the origin
model = model.translate((-center_x, -center_y, -center_z))

# After centering, the center of the upper block is at (0, y_center, z_center)
# The upper block is still at the top face, so the hole should be drilled at (0, y_hole, 0), through the entire object

# Drill the hole through both blocks at the center of the upper section
model = (
    model
    .faces('>Z')
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, base_height + upper_height)
)

# Export to STL
model.val().exportStl("MCTS.stl")