import cadquery as cq
# Dimensions
base_length = 0.647727
base_width = 0.051136
base_height = 0.025568
square_width = base_width
square_length = base_length / 16  # 0.040483
square_height = base_height / 3   # 0.008523

# Create base rectangle (long, flat box)
result = cq.Workplane('XY').box(base_length, base_width, base_height)

# Positions for the two squares: centered on Y, at both ends of X, on top face
square_y = 0  # centered on Y
square_z = base_height / 2 + square_height / 2  # on top of the base
x_offset = (base_length / 2) - (square_length / 2)

# First square at +X edge
result = result.union(
    cq.Workplane('XY').transformed(offset=(x_offset, square_y, square_z))
    .box(square_length, square_width, square_height)
)

# Second square at -X edge
result = result.union(
    cq.Workplane('XY').transformed(offset=(-x_offset, square_y, square_z))
    .box(square_length, square_width, square_height)
)

result.val().exportStl("MCTS_with_Const.stl")
