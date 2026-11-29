import cadquery as cq

# Dimensions in meters
vertical_length = 0.036
vertical_width = 0.0135
vertical_height = 0.9

horizontal_length = 0.24
horizontal_width = 0.0135  # same as vertical_width
horizontal_thickness = 0.036  # same as vertical_length

distance_from_top = 0.15  # vertical distance from top to bottom face of horizontal bar

# Create the main vertical body
vertical = (
    cq.Workplane("XY")
    .box(vertical_length, vertical_width, vertical_height, centered=(True, True, False))
)

# Calculate Z position for the bottom face of the horizontal bar
horizontal_z = vertical_height - distance_from_top - horizontal_thickness / 2

# The horizontal bar's center should be horizontally aligned (X) with the vertical body
# and its width (Y) should match the vertical body
horizontal = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=horizontal_z)
    .box(horizontal_length, horizontal_width, horizontal_thickness, centered=(True, True, True))
)

# Combine to form the T-shaped solid
result = vertical.union(horizontal)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
