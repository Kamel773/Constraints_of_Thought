import cadquery as cq

# Dimensions (in meters)
vertical_length = 0.036    # X direction (thickness of stem)
vertical_width = 0.0135    # Y direction (width of stem)
vertical_height = 0.9      # Z direction (height of stem)

horizontal_length = 0.24   # X direction (length of top bar)
horizontal_width = 0.0135  # Y direction (same as stem)
horizontal_thickness = 0.036 # Z direction (depth, same as stem thickness)

# 1. Create the vertical rectangle and extrude
vertical = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# 2. Position and create the horizontal bar
# The top of the horizontal bar should be 0.15 below the top of the stem
# So, its bottom face is at (vertical_height - 0.15 - horizontal_thickness)
# Center the bar horizontally on the stem
horizontal_z = vertical_height - 0.15 - horizontal_thickness
horizontal = (
    cq.Workplane("XY")
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_thickness)
    .translate((0, 0, horizontal_z))
)

# 3. Combine both bodies (union)
result = vertical.union(horizontal)

# Export as STL
result.val().exportStl("MCTS.stl")