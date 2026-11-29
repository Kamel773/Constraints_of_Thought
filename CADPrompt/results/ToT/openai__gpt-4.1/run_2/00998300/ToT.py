import cadquery as cq

# All units in meters
vertical_length = 0.036
vertical_width = 0.0135
vertical_height = 0.9

horizontal_length = 0.24
horizontal_width = 0.0135
horizontal_height = 0.036  # thickness same as vertical_length

top_offset = 0.15  # distance from top where the horizontal rectangle is placed

# Create the vertical bar
vertical_bar = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# The horizontal bar should be placed so that its center is at vertical_height - top_offset - (horizontal_width/2)
# We'll use the same z=0 reference for both parts.
horizontal_bar_z = vertical_height - top_offset - (horizontal_width / 2)

# The horizontal bar's long axis is along X, so we move its center along Z and Y to match the vertical bar
horizontal_bar = (
    cq.Workplane("XY")
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_height)
    .translate((0, 0, horizontal_bar_z))
    .translate((vertical_length / 2 - horizontal_height / 2, 0, 0))  # Skewed: protrudes off the face
)

# Combine both bars
T_shape = vertical_bar.union(horizontal_bar)

# Export as STL
T_shape.val().exportStl("ToT.stl")