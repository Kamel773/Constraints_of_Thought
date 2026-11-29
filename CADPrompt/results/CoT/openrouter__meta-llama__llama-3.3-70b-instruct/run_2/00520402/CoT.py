from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.0392875)
              .extrude(0.75)
              .faces("<Z")
              .rect(0.078575/2, 0.078575/2)
              .cutThruAll()
              .workplane(offset=0.75/2)
              .circle(0.029159)
              .extrude(0.75, combine=False)
              .faces(">Z")
              .rect(0.058318/2, 0.058318/2)
              .cutThruAll())

cut = (cq.Workplane("XY")
         .circle(0.039327)
         .extrude(0.1, combine=False))

cylinder = cylinder.cut(cut)

cylinder = cylinder.rotate((0,0,1), (0,0,0), 90)

cylinder = cylinder.translate((0, 0, -0.75/2))

cylinder.val().exportStl("CoT.stl")