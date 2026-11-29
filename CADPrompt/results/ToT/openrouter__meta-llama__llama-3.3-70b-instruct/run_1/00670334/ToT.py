from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.75, 0.4)
       .extrude(0.2375)
       .faces("+Z")
       .hole(0.059375))

tot.val().exportStl("ToT.stl")