import cadquery as cq
length = 0.647727
width = 0.051136
height = 0.025568
sq_length = length / 16
sq_width = width
sq_height = height / 3
main_rect = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
sq_x_offset = (length / 2) - (sq_length / 2)
left_sq = cq.Workplane("XY").workplane(offset=height).center(-sq_x_offset, 0).box(sq_length, sq_width, sq_height, centered=(True, True, False))
right_sq = cq.Workplane("XY").workplane(offset=height).center(sq_x_offset, 0).box(sq_length, sq_width, sq_height, centered=(True, True, False))
result = main_rect.union(left_sq).union(right_sq)
result.val().exportStl("MCTS_with_Const.stl")