from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.749023)
              .extrude(0.6))

cylinder = (cylinder
              .faces(">Z")
              .hole(0.374063))

cylinder = (cylinder
              .workplane(offset=0.6/2, centerOption="CenterOfMass")
              .rect(0.0944135, 0.749023)
              .extrude(0.6)
              .translate((0.749023/2 + 0.142454, 0, 0)))

cylinder = (cylinder
              .union(cq.Workplane("XY")
                       .circle(0.749023)
                       .extrude(0.6)
                       .faces(">Z")
                       .hole(0.374063)))

cylinder.val().exportStl("CoT.stl")