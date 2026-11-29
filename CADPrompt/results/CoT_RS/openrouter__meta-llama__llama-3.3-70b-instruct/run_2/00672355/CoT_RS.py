from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.475).extrude(0.475)
rectangle = cq.Workplane("XY").rect(0.38, 0.7).extrude(0.0275)
result = cylinder.union(rectangle.translate((0, 0, 0.475 - 0.0275)))
result.val().exportStl("CoT_RS.stl")