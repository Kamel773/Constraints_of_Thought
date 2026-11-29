from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.428571)
              .extrude(0.75)
              .faces("<Z")
              .hole(0.267857))

cylinder.val().exportStl("CoT.stl")