import cadquery as cq

# Dimensions (in meters)
vertical_length = 0.036      # X
vertical_width = 0.0135      # Y
vertical_height = 0.9        # Z

horizontal_length = 0.24     # X (long axis)
horizontal_width = 0.0135    # Y
horizontal_height = 0.036    # Z (thickness, same as vertical_length)

# Position for the horizontal bar:
# The bar is placed 0.15m below the top; so its bottom face is at z = vertical_height - 0.15 - horizontal_height
bar_bottom_z = vertical_height - 0.15 - horizontal_height
bar_center_z = bar_bottom_z + horizontal_height / 2

# The vertical rectangle (standing up, long in Z)
vertical = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# The horizontal rectangle (centered in X, protruding in X, matching in Y)
horizontal = (
    cq.Workplane("XY")
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_height)
    .translate((0, 0, bar_bottom_z))
)

# Combine the two shapes
result = vertical.union(horizontal)

# Export
result.val().exportStl("CoT.stl")