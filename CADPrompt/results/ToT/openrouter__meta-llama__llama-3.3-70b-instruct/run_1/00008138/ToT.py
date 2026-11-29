from cadquery import cq

cq = cq
result = (cq.Workplane("XY")
           .circle(0.03906).extrude(0.75)
           .faces(">Z")
           .fillet(0.01)
           .hole(0.02337))
result.val().exportStl("ToT.stl")