import cadquery as cq

# Dimensions
rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568
square_width = rect_width
square_length = rect_length / 16.0  # 0.040483
square_height = rect_height / 3.0  # 0.008523

# Base rectangle
base = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Positions for the two squares (centered on the short edges)
square_offset_x = (rect_length / 2.0) - (square_length / 2.0)
square_center_y = 0  # Centered along the width
square_z = 0  # Place on top of base

# First square
square1 = (
    cq.Workplane('XY')
    .center(square_offset_x, square_center_y)
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Second square
square2 = (
    cq.Workplane('XY')
    .center(-square_offset_x, square_center_y)
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Combine all
result = base.union(square1).union(square2)

# Export STL
result.val().exportStl("MCTS_with_CoT.stl")