import cadquery as cq
base_length = 0.647727
base_width = 0.051136
base_height = 0.025568
square_width = base_width
square_length = base_length / 16
square_height = base_height / 3
result = cq.Workplane('XY').box(base_length, base_width, base_height)
square_y = 0
x_offset = (base_length / 2) - (square_length / 2)
result = result.union(
    cq.Workplane('XY').transformed(offset=(x_offset, square_y, base_height / 2 + square_height / 2))
    .box(square_length, square_width, square_height)
)
result = result.union(
    cq.Workplane('XY').transformed(offset=(-x_offset, square_y, base_height / 2 + square_height / 2))
    .box(square_length, square_width, square_height)
)
result.val().exportStl("MCTS_with_Const.stl")
