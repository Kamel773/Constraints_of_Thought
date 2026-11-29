import cadquery as cq

# Block dimensions
block_length = 0.448905
block_width = 0.75
block_height = 0.136861

# Hole dimensions
hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = 0.02  # Rounded corner radius for holes

# Hole positioning
hole_spacing = 0.104015  # Space between the two holes (edge to edge)
hole_center_y = 0  # Centered in Y (width direction)

# Calculate center positions for the holes
hole_total_width = 2 * hole_width + hole_spacing
hole_offset_x = (hole_width / 2) + (hole_spacing / 2)

# Start building the cinder block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Create the two holes with rounded corners
for x_sign in [-1, 1]:
    hole_center_x = x_sign * hole_offset_x
    result = (
        result.faces('>Z').workplane()
        .center(hole_center_x, hole_center_y)
        .rect(hole_length, hole_width, forConstruction=False)
        .fillet(hole_corner_radius, [-1, -2, -3, -4])  # Fillet all corners
        .cutBlind(-block_height)
    )

# Export to STL
result.val().exportStl("ToT.stl")