import cadquery as cq
result = cq.Workplane('XY').rect(0.375, 0.11438).extrude(0.75).fillet(0.0375)
result.val().exportStl('CTP.stl')