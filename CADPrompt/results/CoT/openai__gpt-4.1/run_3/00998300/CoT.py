import cadquery as cq

# Dimensions (all in meters)
vertical_length = 0.036       # X (depth for extrusion)
vertical_width = 0.0135       # Y (rectangle width)
vertical_height = 0.9         # Z (rectangle height)

horizontal_length = 0.24      # Y (horizontal rectangle length)
horizontal_width = 0.0135     # X (horizontal rectangle width, matches vertical)
horizontal_extrude = 0.036    # Z (horizontal rectangle extrusion, matches vertical rectangle thickness)

# Calculate vertical rectangle center
vertical_rect = (
    cq.Workplane("XY")
    .rect(vertical_width, vertical_length)
    .extrude(vertical_height)
)

# The horizontal rectangle will be centered in X, and placed such that its bottom face is 0.15 m below the top of the vertical rectangle
horizontal_center_z = vertical_height - 0.15 - (horizontal_extrude / 2)

# The horizontal rectangle is centered in X, and its length extends along Y
horizontal_rect = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_extrude)
    .translate((0, 0, horizontal_center_z))
)

# Combine both parts to form the T shape
T_shape = vertical_rect.union(horizontal_rect)

# Export as STL
T_shape.val().exportStl("CoT.stl")