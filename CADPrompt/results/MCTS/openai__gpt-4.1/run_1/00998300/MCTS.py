import cadquery as cq

# Dimensions (in meters)
vertical_length = 0.036      # Depth (extrude)
vertical_width = 0.0135      # Thickness
vertical_height = 0.9        # Height

horizontal_length = 0.24     # Length of the 'bar' (the horizontal part)
horizontal_width = 0.0135    # Thickness (same as vertical)
horizontal_depth = 0.036     # Extrude depth (same as vertical_length)
horizontal_offset_from_top = 0.15  # Distance below the top of the vertical section

# 1. Create the vertical rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(vertical_width, vertical_length, centered=True)
    .extrude(vertical_height)
)

# 2. Calculate placement for the horizontal rectangle
# The bottom face of the horizontal bar is at z = vertical_height - horizontal_offset_from_top - horizontal_width/2
# The center of the horizontal bar in z is:
horiz_center_z = vertical_height - horizontal_offset_from_top - (horizontal_width / 2)

# The center of the vertical body in X is 0. The horizontal bar should be centered in Z and X.
# Place the horizontal bar so that it passes through the vertical body, matching thickness (Y) and depth (X)

horizontal_bar = (
    cq.Workplane("XY")
    .workplane(offset=horiz_center_z)
    .rect(horizontal_length, horizontal_width, centered=True)
    .extrude(horizontal_depth)
    # Move the horizontal bar to align in X with the vertical body
    .translate((0, 0, 0))
)

# 3. Combine vertical and horizontal
result = result.union(horizontal_bar)

# 4. Export as STL
result.val().exportStl("MCTS.stl")