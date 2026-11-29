from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.375)
           .extrude(1.5)
           .faces(">Z")
           .hole(0.15625))
result.val().exportStl("ToT.stl")