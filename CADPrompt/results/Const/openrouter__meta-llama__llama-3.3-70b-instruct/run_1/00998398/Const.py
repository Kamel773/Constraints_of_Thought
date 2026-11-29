from cadquery import cq

top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75 * 2

top_vertex = (0, top_height)
mid_left_vertex = (-mid_length/2 + mid_shift, 0)
bottom_left_vertex = (-bottom_length/2 + bottom_shift, -bottom_height)
bottom_right_vertex = (bottom_length/2 + bottom_shift, -bottom_height)
mid_right_vertex = (mid_length/2 + mid_shift, 0)

pentagon = cq.Workplane("XY").polyline([top_vertex, mid_left_vertex, bottom_left_vertex, bottom_right_vertex, mid_right_vertex]).close()
prism = pentagon.extrude(extrude_length)

result = prism.val()
result.exportStl("Const.stl")