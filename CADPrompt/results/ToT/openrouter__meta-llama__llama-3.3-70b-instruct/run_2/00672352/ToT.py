from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.75, 0.375)
       .extrude(0.015611)
       .faces(">Z")
       .hole(0.046875, 0.015625 + 0.09375/2, 0.015625 + 0.09375/2))

tot.val().exportStl("ToT.stl")