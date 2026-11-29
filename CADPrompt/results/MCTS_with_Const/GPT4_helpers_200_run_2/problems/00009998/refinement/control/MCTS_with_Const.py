import cadquery as cq
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
base = cq.Workplane('XY').rect(rect_length, rect_width).extrude(rect_height)
cyl_x = -rect_length/2 + cyl_radius + 1e-6
cyl_y = 0
cylinder = cq.Workplane('XY').moveTo(cyl_x, cyl_y).workplane(offset=rect_height).circle(cyl_radius).extrude(cyl_height)
result = base.union(cylinder)
result.val().exportStl("MCTS_with_Const.stl")