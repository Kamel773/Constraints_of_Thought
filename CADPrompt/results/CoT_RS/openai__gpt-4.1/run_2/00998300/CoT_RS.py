import cadquery as cq

# Dimensions (all in meters)
vertical_length = 0.036      # X
vertical_width = 0.0135      # Y
vertical_height = 0.9        # Z

horizontal_length = 0.24     # X
horizontal_width = 0.0135    # Y
horizontal_thickness = 0.036 # Z

# Positioning
# The horizontal bar's center is 0.15 m below the top of the vertical bar
vertical_top_z = vertical_height / 2
horizontal_center_z = vertical_top_z - 0.15 - (horizontal_thickness / 2)  # Center Z of horizontal bar

# Create vertical rectangle (standing tall)
vertical = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height, both=True)
)

# Create horizontal rectangle (bar)
horizontal = (
    cq.Workplane("XY")
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_thickness, both=True)
    # Move bar to correct position:
    .translate((0, 0, horizontal_center_z))
)

# Union the two to make the T-shape
result = vertical.union(horizontal)

# Export as STL
result.val().exportStl("CoT_RS.stl")