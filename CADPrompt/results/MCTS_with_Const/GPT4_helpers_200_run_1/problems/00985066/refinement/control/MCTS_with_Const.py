import cadquery as cq
col_length = 0.05
col_width = 0.35
col_height = 0.725
horiz_length = 1.175
horiz_width = 0.35
horiz_height = 0.025
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height, centered=(False, True, False))
    .translate((0, 0, 0))
)
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height, centered=(False, True, False))
    .translate((col_length + horiz_length, 0, 0))
)
horiz = (
    cq.Workplane("XY")
    .box(horiz_length, horiz_width, horiz_height, centered=(False, True, False))
    .translate((col_length, 0, col_height))
)
result = left_col.union(right_col).union(horiz)
result.val().exportStl("MCTS_with_Const.stl")
