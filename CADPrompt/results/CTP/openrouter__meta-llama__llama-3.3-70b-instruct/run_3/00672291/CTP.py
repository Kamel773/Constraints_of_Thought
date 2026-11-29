import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.3).extrude(0.015).union(cq.Workplane('XY').rect(0.15, 0.015).translate((0, 0.3 - 0.015)).extrude(0.015))
result.val().exportStl('CTP.stl')