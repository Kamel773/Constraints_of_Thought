from cadquery import cq

cylinder1 = cq.Workplane("XY").circle(0.75).extrude(0.06)
cylinder2 = cq.Workplane("XY").circle(0.375).extrude(0.375)
cylinder = cylinder1.cut(cylinder2)
rectangle = cq.Workplane("XY").rect(0.21, 0.45).extrude(0.06)
result = cylinder.cut(rectangle.translate((0.375 + 0.12 + 0.105, 0)))
result.val().exportStl("CoT.stl")