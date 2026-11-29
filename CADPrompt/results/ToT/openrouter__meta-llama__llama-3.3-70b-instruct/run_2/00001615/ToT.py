from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.3).extrude(1.5)
rectangular_cut = cq.Workplane("XY").rect(0.6, 0.235).extrude(0.292)
result = cylinder - rectangular_cut.translate((0, 0, 1.5 - 0.292))
result.val().exportStl("ToT.stl")