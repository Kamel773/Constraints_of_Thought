from cadquery import cq

cylinder = cq.Workplane("XY").cylinder(0.3, 1.5)
rectangular_cut = cq.Workplane("XY").rect(0.6, 0.235).extrude(-0.292)
result = cylinder.cut(rectangular_cut.val().translate((0, 0, 1.5 - 0.292)))
result.val().exportStl("CoT_RS.stl")