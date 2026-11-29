import cadquery as cq
rect_width = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75
tri_height = tri_base
apex_y = rect_height + tri_height
p0 = (-rect_width/2, 0)
p1 = (rect_width/2, 0)
p2 = (rect_width/2, rect_height)
p3 = (tri_base/2, rect_height)
p4 = (0, apex_y)
p5 = (-tri_base/2, rect_height)
p6 = (-rect_width/2, rect_height)
pent_points = [p0, p1, p2, p3, p4, p5, p6]
result = cq.Workplane("XY").polyline(pent_points).close().extrude(prism_width)
result.val().exportStl("MCTS_with_Const.stl")