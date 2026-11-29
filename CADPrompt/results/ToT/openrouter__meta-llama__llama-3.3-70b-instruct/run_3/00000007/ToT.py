from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.20923)
           )
result.val().exportStl("ToT.stl")