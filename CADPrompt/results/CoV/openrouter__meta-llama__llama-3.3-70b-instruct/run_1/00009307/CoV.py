import cadquery as cq

table = cq.Workplane("XY").box(1.5, 0.32143, 0.064286)
leg = cq.Workplane("XY").box(0.064286, 0.32143, 0.47129)
leg1 = leg.translate((-0.75 + 0.5, 0, 0.064286))
leg2 = leg.translate((0.75 - 0.5, 0, 0.064286))
result = table.union(leg1).union(leg2)
result.val().exportStl("CoV.stl")