import cadquery as cq

# Dimensions in meters
vertical_rect_length = 0.036    # Along X (thickness)
vertical_rect_width = 0.0135    # Along Y (width)
vertical_rect_height = 0.9      # Along Z (height)

horizontal_rect_length = 0.24   # Along Y (length)
horizontal_rect_width = 0.0135  # Along X (thickness)
horizontal_rect_height = 0.036  # Along Z (extrude thickness, matches vertical thickness)

# Positioning
vertical_rect_top_z = vertical_rect_height / 2
horizontal_rect_center_z = vertical_rect_top_z - 0.15 - (horizontal_rect_height / 2)

# 1. Create the vertical rectangle and extrude
vertical = (
    cq.Workplane("XY")
    .rect(vertical_rect_length, vertical_rect_width)
    .extrude(vertical_rect_height)
)

# 2. Create the horizontal rectangle and extrude
# Place its center at X=0, Y=0, Z=vertical_rect_top_z - 0.15 - (horizontal_rect_height/2)
horizontal = (
    cq.Workplane("XY")
    .workplane(offset=horizontal_rect_center_z)
    .rect(horizontal_rect_length, horizontal_rect_width)
    .extrude(horizontal_rect_height)
)

# 3. Combine both to form the T-shape
T_shape = vertical.union(horizontal)

# 4. Export as STL
T_shape.val().exportStl("CoT_RS.stl")