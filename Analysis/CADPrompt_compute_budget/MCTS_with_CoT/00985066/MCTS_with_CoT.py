import cadquery as cq

col_len = 0.05
col_width = 0.35
col_height = 0.725
hor_len = 1.175
hor_width = 0.35
hor_height = 0.025
fillet_r = 0.015

half_hor_len = hor_len / 2
half_hor_width = hor_width / 2
half_col_len = col_len / 2
half_col_width = col_width / 2

left_col = (
    cq.Workplane("XY")
    .center(-half_hor_len + half_col_len, 0)
    .box(col_len, col_width, col_height, centered=(True, True, False))
)

right_col = (
    cq.Workplane("XY")
    .center(half_hor_len - half_col_len, 0)
    .box(col_len, col_width, col_height, centered=(True, True, False))
)

hor_sec = (
    cq.Workplane("XY")
    .center(0, 0)
    .transformed(offset=(0, 0, col_height - hor_height))
    .box(hor_len, hor_width, hor_height, centered=(True, True, False))
)

result = left_col.union(right_col).union(hor_sec)

result = result.edges("<Z or >Z").fillet(fillet_r)

result.val().exportStl("MCTS_with_CoT.stl")