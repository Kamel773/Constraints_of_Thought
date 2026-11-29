from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.9375, 1.5)
       .extrude(0.375)
       .faces(">Z")
       .workplane()
       .rect(0.234375, 0.328125)
       .extrude(0.375)
       .union(
           cq.Workplane("XY")
           .rect(0.9375, 0.328125)
           .extrude(0.375)
       )
       .translate((0, 0, 0.1875))
)
tot.val().exportStl("ToT.stl")