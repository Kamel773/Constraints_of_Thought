from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(1.5 / 2)
              .extrude(0.09494)
              .faces("<Z")
              .hole(0.93038 / 2)
              )

cylinder.val().exportStl("CoT.stl")