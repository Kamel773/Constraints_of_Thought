import cadquery as cq
cyl_diameter = 0.249945
cyl_height = 0.75
z_offset = 0.125404
cyl1 = cq.Workplane('XY').cylinder(cyl_height, cyl_diameter, centered=(True, True, True))
cyl2 = cq.Workplane('XY').cylinder(cyl_height, cyl_diameter, centered=(True, True, True)).translate((0, 0, z_offset))
crescent = cyl1.cut(cyl2)
crescent = crescent.translate((0, -cyl_height / 2, 0))
crescent.val().exportStl("MCTS_with_CoT.stl")