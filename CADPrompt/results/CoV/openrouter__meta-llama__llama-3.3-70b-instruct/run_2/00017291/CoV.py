import cadquery as cq
result = cq.Workplane("XY").box(0.747683, 0.747683, 0.747683)
result2 = cq.Workplane("XY").polyline([(0, 0), (0.498375, 0), (0, 0.498375)]).close().extrude(0.747683)
result2 = result2.translate((0.2493065, 0.2493065, 0))
result = result.union(result2)
result.val().exportStl("CoV.stl")