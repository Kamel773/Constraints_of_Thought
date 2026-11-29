import cadquery as cq
height = 0.75
cyl_dia = 0.249945
cyl_shift = 0.125404
cyl1 = cq.Workplane('XY').circle(cyl_dia/2).extrude(height)
cyl2 = cq.Workplane('XY').circle(cyl_dia/2).extrude(height).translate((0, 0, cyl_shift))
crescent = cyl1.cut(cyl2)
result = crescent.translate((0, -height/2, 0))
result.val().exportStl("MCTS_with_Const.stl")