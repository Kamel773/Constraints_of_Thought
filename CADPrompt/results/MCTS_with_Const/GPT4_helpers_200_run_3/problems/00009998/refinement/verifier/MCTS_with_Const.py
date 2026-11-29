import cadquery as cq
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
result = cq.Workplane('XY').box(rect_length, rect_width, rect_height)
cyl_center_x = rect_length / 2 - cyl_radius
cyl_center_y = 0
cyl_base_z = rect_height / 2
cylinder = cq.Workplane('XY').transformed(offset=(cyl_center_x, cyl_center_y, cyl_base_z)).circle(cyl_radius).extrude(cyl_height)
result = result.union(cylinder)
result.val().exportStl("MCTS_with_Const.stl")