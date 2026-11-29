from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.375)
              .extrude(1.5)
              .faces("<Z")
              .workplane()
              .circle(0.15625)
              .cutThruAll())

cylinder.val().exportStl("CoT_RS.stl")