from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(1.5 / 2)
              .extrude(0.381001)
              .faces("+Z")
              .workplane()
              .circle(0.060198 / 2)
              .cutThruAll()
             )

cylinder.val().exportStl("CoT_RS.stl")