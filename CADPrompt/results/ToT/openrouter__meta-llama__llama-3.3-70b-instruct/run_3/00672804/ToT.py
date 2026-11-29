from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(1.5, 1.5)
       .extrude(0.1125)
       .faces("+Z")
       .hole(0.075))
tot.val().exportStl("ToT.stl")