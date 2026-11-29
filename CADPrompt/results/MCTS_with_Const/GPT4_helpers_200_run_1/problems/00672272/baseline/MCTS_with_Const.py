import cadquery as cq

# Dimensions
length = 0.647727
width = 0.051136
height = 0.025568
square_length = length / 16  # 0.040483
square_width = width         # 0.051136
square_height = height / 3  # 0.008523

# Main body
result = cq.Workplane("XY").box(length, width, height)

# Positions for the two squares (centered on the short edges)
square_offset_x = (length / 2) - (square_length / 2)
square_y = 0  # centered in Y
square_z = (height / 2) + (square_height / 2)  # sits on top of main body

# First square (positive X edge)
result = result.union(
    cq.Workplane("XY")
      .center(square_offset_x, square_y)
      .box(square_length, square_width, square_height)
      .translate((0, 0, square_z))
)

# Second square (negative X edge)
result = result.union(
    cq.Workplane("XY")
      .center(-square_offset_x, square_y)
      .box(square_length, square_width, square_height)
      .translate((0, 0, square_z))
)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
