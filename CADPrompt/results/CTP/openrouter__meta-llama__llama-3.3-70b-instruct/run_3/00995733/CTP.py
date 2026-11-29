import cadquery as cq
result = cq.Workplane('XY').moveTo(0.024896, 0).lineTo(0, 0).spline([(0, 0), (0, 0.752339)]).close().extrude(0.018672)
result.val().exportStl('CTP.stl')