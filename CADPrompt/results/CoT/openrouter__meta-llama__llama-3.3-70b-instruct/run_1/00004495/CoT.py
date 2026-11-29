from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.428571 / 2)
              .extrude(0.75)
              .faces("<Z")
              .hole(0.267857 / 2)
              )

cylinder.val().exportStl("CoT.stl")