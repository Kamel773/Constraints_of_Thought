from cadquery import cq

tabletop = cq.Workplane("XY").rect(1.20302, 0.55872).extrude(0.020134)
leg1 = cq.Workplane("XY").rect(0.060403, 0.060403).extrude(0.75).translate((0, 0, -0.75))
leg2 = leg1.translate((1.20302 - 0.060403, 0, 0))
leg3 = leg1.translate((1.20302 - 0.060403, 0.55872 - 0.060403, 0))
leg4 = leg1.translate((0, 0.55872 - 0.060403, 0))
table = tabletop.union(leg1).union(leg2).union(leg3).union(leg4)
result = table.val()
result.exportStl("Const.stl")