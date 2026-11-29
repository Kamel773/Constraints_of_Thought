from cadquery import cq

desk = (cq.Workplane("XY").rect(1.5, 0.32143).extrude(0.064286))
leg1 = (cq.Workplane("XY").rect(0.064286, 0.32143).extrude(0.47129))
leg2 = (cq.Workplane("XY").rect(0.064286, 0.32143).extrude(0.47129))
table = desk.union(leg1.translate((0.25, -0.160715, 0.064286)))
table = table.union(leg2.translate((1.25, -0.160715, 0.064286)))
table.val().exportStl("CoT.stl")