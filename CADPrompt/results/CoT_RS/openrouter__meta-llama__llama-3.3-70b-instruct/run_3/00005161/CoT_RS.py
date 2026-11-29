from cadquery import cq

cylinder1 = cq.Workplane("XY").circle(0.38527 / 2).extrude(0.256849)
cylinder2 = (cq.Workplane("XY")
                 .circle(0.256849 / 2)
                 .extrude(0.493151))

assembly = cylinder1.union(cylinder2)
result = assembly.val().exportStl("CoT_RS.stl")