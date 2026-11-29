import cadquery as cq
result = cq.Workplane('XY').moveTo(0, 0).line(0.024896, 0).spline([(0.024896, 0), (0.024896 + 0.376067, 0.376067), (0.024896 + 0.752339, 0.752339)]).line(0.024896 + 0.752339, 0.828673).close().extrude(0.018672)
result.val().exportStl('CTP.stl')