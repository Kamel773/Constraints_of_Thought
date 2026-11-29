import cadquery as cq
result = cq.Workplane('XY').box(15974, 0.362338, 0.362338)
result = result.cut(cq.Workplane('XY').box(0.954546, 0.261039, 0.314632).translate((0.052597, 0.05065, 0)))
leg = cq.Workplane('XY').box(0.041039, 0.136796, 0.314632)
result = result.union(leg.translate((-0.509387, -0.180699,-0.362338)))
result = result.union(leg.translate((0.509387, -0.180699, -0.362338)))
rod = cq.Workplane('XY').circle(54261).extrude(1.01874)
result = result.union(rod.translate((0, -0.180699, -0.37657)))
result.val().exportStl('CoV.stl')