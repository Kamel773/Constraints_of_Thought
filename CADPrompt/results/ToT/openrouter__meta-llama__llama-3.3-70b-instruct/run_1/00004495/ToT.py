from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.428571)
           .extrude(0.75)
           .faces("<Z")
           .hole(0.267857))
result.val().exportStl("ToT.stl")