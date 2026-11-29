import cadquery as cq

# Dimensions in meters
vertical_length = 0.036     # X direction (thickness)
vertical_width = 0.0135     # Y direction (width)
vertical_height = 0.9       # Z direction (vertical)

horizontal_length = 0.24    # X direction (along bar)
horizontal_width = 0.0135   # Y direction (same as vertical_width)
horizontal_thickness = 0.036 # Z direction (same as vertical_length)

distance_from_top = 0.15    # vertical distance from vertical top to top face of horizontal bar

# Create the main vertical body (box centered in X, Y; bottom at Z=0)
vertical = (
    cq.Workplane("XY")
    .box(vertical_length, vertical_width, vertical_height, centered=(True, True, False))
)

# Place the horizontal bar: its TOP face is 0.15m below the vertical bar's TOP face.
# So its center is at Z = vertical_height - distance_from_top - (horizontal_thickness/2)
horizontal_center_z = vertical_height - distance_from_top - (horizontal_thickness/2)

horizontal = (
    cq.Workplane("XY")
    .workplane(offset=horizontal_center_z)
    .box(horizontal_length, horizontal_width, horizontal_thickness, centered=(True, True, True))
)

# Combine the two solids
result = vertical.union(horizontal)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
