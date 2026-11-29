from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.428571 / 2).extrude(0.75)
           .faces("<Z")
           .circle(0.267857 / 2).extrude(0.75)
           .faces(">Z")
           .fillet(0.01))
result.val().exportStl("ToT.stl")