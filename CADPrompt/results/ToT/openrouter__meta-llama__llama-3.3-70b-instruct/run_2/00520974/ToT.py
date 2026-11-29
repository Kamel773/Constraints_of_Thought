from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.25, 0.25)
       .extrude(0.5)
       )

tot.val().exportStl("ToT.stl")