import cadquery as cq

# Dimensions (all in meters)
vertical_length = 0.036      # X direction (thickness of T)
vertical_width = 0.0135      # Y direction (width of T stem)
vertical_height = 0.9        # Z direction (height)

horizontal_length = 0.24     # X direction (width of T top)
horizontal_width = 0.0135    # Y direction (same as vertical)
horizontal_thickness = 0.036 # Z direction (same as vertical thickness)

# Position for the horizontal bar (distance from top of vertical bar)
horizontal_offset_from_top = 0.15  # meters
horizontal_bar_z = vertical_height - horizontal_offset_from_top - horizontal_thickness/2

# Create vertical rectangle and extrude
vertical = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# Create horizontal rectangle and extrude
# Place it so it is centered on Y and Z, but along X it overhangs both sides
horizontal = (
    cq.Workplane("XY")
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_thickness)
    .translate((0, 0, horizontal_bar_z))
)

# Combine both parts
result = vertical.union(horizontal)

# Export as STL
result.val().exportStl("CoT_RS.stl")
