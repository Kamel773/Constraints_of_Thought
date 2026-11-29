from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.03906)
              .extrude(0.75)
              .faces(">Z")
              .fillet(0.001)
              .cut(cq.Workplane("XY")
                   .circle(0.02337)
                   .extrude(0.75))
              .translate((0, 0, 0.375)))

cylinder.val().exportStl("CoT.stl")