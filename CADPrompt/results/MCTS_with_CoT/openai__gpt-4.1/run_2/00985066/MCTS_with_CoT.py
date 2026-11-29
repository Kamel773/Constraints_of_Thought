import cadquery as cq

col_width = 0.35
col_length = 0.05
col_height = 0.725
horz_length = 1.175
horz_width = 0.35
horz_height = 0.025

half_horz = horz_length / 2
half_col = col_width / 2
col_x_offset = (horz_length / 2) - (col_length / 2)

left_leg = (cq.Workplane("XY")
    .rect(col_length, col_width)
    .translate((-col_x_offset, 0, 0))
    .extrude(col_height))

right_leg = (cq.Workplane("XY")
    .rect(col_length, col_width)
    .translate((col_x_offset, 0, 0))
    .extrude(col_height))

bottom_section = (cq.Workplane("XY")
    .rect(horz_length, horz_width)
    .translate((0, -((col_width - horz_width)/2), 0))
    .extrude(horz_height))

result = left_leg.union(right_leg).union(bottom_section)

result.val().exportStl("MCTS_with_CoT.stl")