import cadquery as cq
result = cq.Workplane("XY").moveTo(0, 0.375).lineTo(0.75, 0.375).lineTo(0.75, -0.375).lineTo(0,-0.375).threePointArc((0.375, -0.375), (0, 0)).close().extrude(0.16071)
hole = cq.Workplane("XY").circle(0.1875 / 2).extrude(0.16071)
result = result.cut(hole)
result.val().exportStl("CoV.stl")