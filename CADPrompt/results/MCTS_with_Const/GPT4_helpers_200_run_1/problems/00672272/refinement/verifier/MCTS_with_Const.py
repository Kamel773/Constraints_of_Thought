import cadquery as cq

# Dimensions
length = 0.647727
width = 0.051136
height = 0.025568
square_length = length / 16  # 0.040483
square_width = width         # 0.051136
square_height = height / 3  # 0.008523

# Main body
result = cq.Workplane('XY').box(length, width, height)

# Position for the two small rectangles ("squares"), centered on the short edges (Y axis)
square_offset_y = (width / 2)
square_center_y = (width / 2)  # distance from center to short edge
square_center_x = 0  # centered in X
square_z = (height / 2) + (square_height / 2)

# First small rectangle (positive Y edge)
result = result.union(
    cq.Workplane('XY')
      .center(square_center_x, square_center_y)
      .box(square_length, square_width, square_height)
      .translate((0, 0, square_z))
)

# Second small rectangle (negative Y edge)
result = result.union(
    cq.Workplane('XY')
      .center(square_center_x, -square_center_y)
      .box(square_length, square_width, square_height)
      .translate((0, 0, square_z))
)

# Export to STL
result.val().exportStl('MCTS_with_Const.stl')
