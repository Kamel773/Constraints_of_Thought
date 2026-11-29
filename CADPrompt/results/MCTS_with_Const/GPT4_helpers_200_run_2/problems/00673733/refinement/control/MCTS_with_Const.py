import cadquery as cq
cyl_diam = 0.249945
cyl_height = 0.75
z_offset = 0.125404
center_y = -0.5 * cyl_height
cyl1 = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height)
cyl2 = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height).translate((0, 0, z_offset))
crescent = cyl1.cut(cyl2)
result = crescent.translate((0, center_y, 0))
result.val().exportStl("MCTS_with_Const.stl")