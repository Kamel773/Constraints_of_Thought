import cadquery as cq
result = cq.Workplane('XY').circle(0.375).extrude(1.5)
result = result.faces('>Z').fillet(0.1)
result.val().exportStl('CTP.stl')