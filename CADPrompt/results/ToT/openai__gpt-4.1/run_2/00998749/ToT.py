import cadquery as cq

# Dimensions
base_width = 0.440093  # X direction (width)
base_length = 0.143395  # Y direction (length)
base_height = 0.143395  # Z direction (height/thickness)

wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.721321
wall_height = 0.131228

# Fillet/chamfer radius for inside corners
corner_radius = 0.017381

# Translation
trans_x = wall_inner_length / 2 - 0.030417
trans_y = wall_inner_width / 2 - 0.030417 + 0.001564
trans_z = (base_height + wall_height) / 2

# Create the base
box = (
    cq.Workplane('XY')
    .rect(base_width, base_length)
    .extrude(base_height)
)

# Create walls as a hollow extrusion
walls = (
    cq.Workplane('XY').workplane(offset=base_height)
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height)
)

# Add fillet/chamfer to inner wall corners (using fillet for round)
# Select just the inner vertical edges
walls = walls.edges('|Z').filter(
    lambda e: (
        (abs(e.startPoint().x) > 0.01 and abs(e.startPoint().y) > 0.01) and
        (abs(e.startPoint().x) < wall_inner_width/2 + 0.001 or abs(e.startPoint().y) < wall_inner_length/2 + 0.001)
    )
).fillet(corner_radius)

# Combine base and walls
result = box.union(walls)

# Translate to final position
result = result.translate((trans_x, trans_y, trans_z))

# Export as STL
result.val().exportStl("ToT.stl")