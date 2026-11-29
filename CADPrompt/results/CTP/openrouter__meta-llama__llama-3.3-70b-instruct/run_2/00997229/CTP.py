import cadquery as cq
result = cq.Workplane('XY').rect(0.848067, 0.197368).fillet(0.157782 / 2)
result = result.fillet(0.196626 / 2).extrude(1)
result = result.faces('<Z').hole(0.094737 / 2)
result = result.faces('>Z').hole(0.094737 / 2)
result.val().exportStl('CTP.stl')