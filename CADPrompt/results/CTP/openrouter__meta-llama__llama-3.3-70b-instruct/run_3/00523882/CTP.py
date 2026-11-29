import cadquery as cq

drawing = (cq.Workplane("XY").rect(1.11043, 0.55953).extrude(0.625913))
second_drawing = (cq.Workplane("XY").rect(1.27908, 0.619642).extrude(0.75).translate((1.11043 - 1.27908, 0, 0)))
result = drawing.union(second_drawing)
result.val().exportStl("CTP.stl")