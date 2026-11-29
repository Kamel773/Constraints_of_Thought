from cadquery import cq

cylinder = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.375)
           - cq.Workplane("XY")
             .circle(0.1186095)
             .extrude(0.375))

cylinder.val().exportStl("CoT.stl")