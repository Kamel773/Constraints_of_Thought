from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.440903))
result.val().exportStl("ToT.stl")