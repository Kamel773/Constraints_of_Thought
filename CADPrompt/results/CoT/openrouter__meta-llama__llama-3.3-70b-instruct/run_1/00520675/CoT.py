from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.75)
              .extrude(0.6)
              .faces(">Z")
              .shell(-0.075)
              )

cylinder = cylinder.translate((0, 0, -0.6/2))

cylinder.val().exportStl("CoT.stl")