import cadquery as cq
result = cq.Workplane('XY').polygon(3, 0.929516).extrude(-0.3)
result = result.faces('>Z').fillet(0.1)
result.val().exportStl('CTP.stl')