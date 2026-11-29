import cadquery as cq
cyl_diameter = 0.249945
cyl_height = 0.75
z_offset = 0.125404
center_y_offset = -cyl_height / 2
cyl1 = cq.Workplane("XY").cylinder(cyl_height, cyl_diameter)
cyl2 = cq.Workplane("XY").cylinder(cyl_height, cyl_diameter).translate((0, 0, z_offset))
crescent = cyl1.cut(cyl2)
crescent_centered = crescent.translate((0, center_y_offset, 0))
crescent_centered.val().exportStl("MCTS_with_CoT.stl")