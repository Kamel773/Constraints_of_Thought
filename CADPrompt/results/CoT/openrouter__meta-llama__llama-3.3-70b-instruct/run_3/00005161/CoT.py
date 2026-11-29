from cadquery import cq

cylinder1 = (cq.Workplane("XY").circle(0.192635).extrude(0.256849))
cylinder2 = (cq.Workplane("XY").circle(0.1284245).extrude(0.493151))
result = cylinder1.union(cylinder2)
result.val().exportStl("CoT.stl")