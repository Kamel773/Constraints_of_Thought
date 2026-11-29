import cadquery as cq

# Base rectangle
length = 1.5
width = 0.55102
rect_height = 0.08347
base = cq.Workplane('XY').rect(length, width).extrude(rect_height)

# Right square (larger)
square_r_size = 0.438776
square_r_height = 0.280162
right_x = (length / 2) + (square_r_size / 2)
right_square = (
    cq.Workplane('XY')
    .workplane(offset=0)
    .transformed(offset=(right_x, 0, 0))
    .rect(square_r_size, square_r_size)
    .extrude(square_r_height)
)

# Left square (smaller)
square_l_size = 0.331633
square_l_height = 0.127551
left_x = -(length / 2) - (square_l_size / 2)
left_square = (
    cq.Workplane('XY')
    .workplane(offset=0)
    .transformed(offset=(left_x, 0, 0))
    .rect(square_l_size, square_l_size)
    .extrude(square_l_height)
)

# Combine all
result = base.union(right_square).union(left_square)

result.val().exportStl("MCTS_with_Const.stl")