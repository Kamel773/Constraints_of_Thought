from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.75)
           .extrude(0.375)
           .faces(">Z")
           .circle(0.1186095)
           .cutThruAll())
result.val().exportStl("ToT.stl")