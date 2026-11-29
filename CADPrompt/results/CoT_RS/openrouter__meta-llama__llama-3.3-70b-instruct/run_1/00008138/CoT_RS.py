from cadquery import cq

cylinder = (cq.Workplane("XY")
             .circle(0.03906)
             .extrude(0.75)
             .faces(">Z")
             .fillet(0.001)
             .wires()
             .toPending()
             .union(
                 cq.Workplane("XY")
                 .circle(0.0233705)
                 .extrude(0.75)
                 .faces(">Z")
                 .fillet(0.001)
             )
             .translate((0, 0, 0.375))
         )

cylinder.val().exportStl("CoT_RS.stl")