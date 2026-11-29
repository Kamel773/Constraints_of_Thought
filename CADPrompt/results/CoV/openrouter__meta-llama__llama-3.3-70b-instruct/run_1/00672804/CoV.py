import cadquery as cq
result = cq.Workplane('XY').box(1.5, 1.5, 0.1125).faces('>Z').hole(0.075)
result.val().exportStl('CoV.stl')