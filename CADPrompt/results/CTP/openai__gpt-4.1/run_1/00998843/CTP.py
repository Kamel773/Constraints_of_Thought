import cadquery as cq

# Parameters
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Create base
base = cq.Workplane('XY').box(base_length, base_width, base_height)

# Add upper box
upper_offset_y = (base_width / 2) - (upper_width / 2)
upper = (
    cq.Workplane('XY')
    .transformed(offset=(0, upper_offset_y, base_height/2 + upper_height/2))
    .box(upper_length, upper_width, upper_height)
)

# Combine base and upper
combined = base.union(upper)

# Make hole: must be done on the combined solid, not on an empty Workplane
hole_center_y = (base_width / 2) - (upper_width / 2)
model = (
    combined
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, hole_center_y)
    .hole(hole_diameter, base_height + upper_height)
)

# Center the model at origin
bbox = model.val().BoundingBox()
center_x = (bbox.xmax + bbox.xmin) / 2
center_y = (bbox.ymax + bbox.ymin) / 2
center_z = (bbox.zmax + bbox.zmin) / 2
result = model.translate((-center_x, -center_y, -center_z))

# Export STL
result.val().exportStl('CTP.stl')