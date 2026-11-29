import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 058594).extrude(0.216797)
temporary_result = result.edges().fillet(0.029297)
result = temporary_result.val()
result.exportStl('CTP.stl')