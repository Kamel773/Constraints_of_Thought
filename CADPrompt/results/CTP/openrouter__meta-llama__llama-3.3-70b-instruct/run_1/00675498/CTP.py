import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.664347)
result = result.extrude(0.664347)
result.val().exportStl('CTP.stl')