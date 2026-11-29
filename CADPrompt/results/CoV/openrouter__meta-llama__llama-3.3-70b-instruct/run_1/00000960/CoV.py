import cadquery as cq
result = cq.Workplane('XY').box(0.75, 0.75, 0.00195)
result = result.union(cq.Workplane('XY').translate((0.75, 0)).box(0.281257, 0.0625, 0.00195).translate((0, 0, 0.000975)))
result.val().exportStl('CoV.stl')