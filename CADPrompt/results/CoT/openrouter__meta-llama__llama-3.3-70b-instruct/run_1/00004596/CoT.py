from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.375)
              .extrude(1.5)
              .faces("<Z")
              .hole(0.15625))

cylinder.val().exportStl("CoT.stl")