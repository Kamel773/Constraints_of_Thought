import cadquery as cq
result = cq.Workplane('XY').polygon(3, 10).extrude(1).fillet(0.1)
result2 = result.faces('>Z').extrude(-0.1)
result2.val().exportStl('CTP.stl')