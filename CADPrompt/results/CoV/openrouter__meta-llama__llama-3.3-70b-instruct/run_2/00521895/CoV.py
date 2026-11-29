import cadquery as cq
result = cq.Workplane('XY').box(1, 0.75,0.75)
result = result.faces('>Z').hole(0.25)
result = result.faces('<Z').hole(0.25)
result.val().exportStl('CoV.stl')