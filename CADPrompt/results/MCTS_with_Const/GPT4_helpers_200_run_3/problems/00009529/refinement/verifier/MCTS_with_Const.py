import cadquery as cq
length = 1.5
width = 0.55102
height = 0.08347
base = cq.Workplane('XY').box(length, width, height)
sq_r_size = 0.438776
sq_r_height = 0.280162
sq_r_center_x = (length / 2) + (sq_r_size / 2)
sq_r = (
    cq.Workplane('XY')
    .center(sq_r_center_x, 0)
    .box(sq_r_size, sq_r_size, sq_r_height)
)
sq_l_size = 0.331633
sq_l_height = 0.127551
sq_l_center_x = -(length / 2) - (sq_l_size / 2)
sq_l = (
    cq.Workplane('XY')
    .center(sq_l_center_x, 0)
    .box(sq_l_size, sq_l_size, sq_l_height)
)
result = base.union(sq_r).union(sq_l)
result.val().exportStl("MCTS_with_Const.stl")