from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.1875 + 2*0.014063, 0.1875 + 2*0.014063)
       .extrude(0.75)
       .faces("<Z")
       .rect(0.1875, 0.1875)
       .cutThruAll()
       .rotate((1,0,0), (0,0,0), 90)
       )
tot.val().exportStl("ToT.stl")