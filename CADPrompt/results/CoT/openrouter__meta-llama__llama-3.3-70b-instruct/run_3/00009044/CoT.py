from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.75)
              .extrude(0.375)
              .faces("<Z")
              .circle(0.1186095)
              .cutThruAll())

cylinder.val().exportStl("CoT.stl")