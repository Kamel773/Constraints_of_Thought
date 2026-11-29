from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.75)
              .extrude(0.113636)
              .faces(">Z")
              .workplane()
              .circle(0.369318)
              .cutThruAll())

cylinder.val().exportStl("CoT_RS.stl")