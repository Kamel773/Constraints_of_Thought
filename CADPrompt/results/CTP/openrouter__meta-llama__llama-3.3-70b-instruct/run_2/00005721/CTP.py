import cadquery as cq
result = (cq.Workplane('XY').polygon(3, 1.5).extrude(0.00472)).fillet(0.1)
result = result.faces().fillet(0.01)
result.val().exportStl('CTP.stl')