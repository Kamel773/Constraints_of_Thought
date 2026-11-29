import cadquery as cq

cq.Workplane("XY").moveTo(0, 0.024896 / 2).lineTo(0.024896, 0.024896 / 2).lineTo(0.024896, 0.752339).close().extrude(-0.018672).val().exportStl("CTP.stl")