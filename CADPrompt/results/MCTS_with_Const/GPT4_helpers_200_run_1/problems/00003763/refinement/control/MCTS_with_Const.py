import cadquery as cq
h1 = 0.248985
h2 = 0.220645
d1 = 0.192096
d2 = 0.13302
h3 = 0.070261
d3 = 0.250707
hole_d = 0.098666
total_height = h1 + h2 + h3
wp = cq.Workplane("XY")
cyl1 = wp.circle(d1/2).extrude(h1)
cyl2 = wp.circle(d2/2).extrude(h2).translate((0,0,-h2))
cyl3 = wp.circle(d3/2).extrude(h3).translate((0,0,-h2-h3))
assembly = cyl1.union(cyl2).union(cyl3)
hole = cq.Workplane("XY").circle(hole_d/2).extrude(total_height)
hole = hole.translate((0,0,-h2-h3))
result = assembly.cut(hole)
result.val().exportStl("MCTS_with_Const.stl")