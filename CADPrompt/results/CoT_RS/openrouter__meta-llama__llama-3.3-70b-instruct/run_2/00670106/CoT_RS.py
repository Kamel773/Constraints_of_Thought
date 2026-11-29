from cadquery import cq

cylinder = (cq.Workplane("XY")
             .circle(0.75)
             .extrude(0.440903))

cylinder.val().exportStl("CoT_RS.stl")