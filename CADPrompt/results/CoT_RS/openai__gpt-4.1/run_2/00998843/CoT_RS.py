import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Calculate offsets
y_offset = (base_width - upper_width) / 2

# Create the base rectangle
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create the upper rectangle at one end (along Y+)
upper = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=(0, (base_width/2 - upper_width/2), 0))
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Combine base and upper
model = base.union(upper)

# Position for hole: center of upper block
hole_center_y = (base_width/2 - upper_width/2) + upper_width/2

# Drill hole through both tiers
model = (
    model.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(0, hole_center_y - base_width/2)
    .hole(hole_diameter, base_height + upper_height)
)

# Find bounding box and reposition to origin
bbox = model.val().BoundingBox()
center_x = (bbox.xmax + bbox.xmin) / 2
center_y = (bbox.ymax + bbox.ymin) / 2
center_z = (bbox.zmax + bbox.zmin) / 2

model = model.translate((-center_x, -center_y, -center_z))

# Export as STL
model.val().exportStl("CoT_RS.stl")