import cadquery as cq
result = cq.Workplane('XY').box(0.5, 0.75, 0.15)
result = result.union(cq.Workplane('XY').workplane(0.15).box(0.5, 0.35, 0.15).translate((0, 0.2, 0)))
result = result.faces('>Z').hole(0.1)
result = result.translate((-0.25, -0.55, -0.075))
result.val().exportStl('CoV.stl')