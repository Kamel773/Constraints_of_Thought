from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.02262 / 2)
              .extrude(0.75)
              )

hole1 = (cq.Workplane("XY")
           .circle(0.015476 / 2)
           .extrude(0.75)
           )

hole2 = (cq.Workplane("XY")
           .circle(0.015476 / 2)
           .extrude(0.75)
           )

hole3 = (cq.Workplane("XY")
           .circle(0.015476 / 2)
           .extrude(0.75)
           )

assembly = (cylinder
              .faces(">Z")
              .hole(0.015476 / 2)
              .translate((0, 0, 0.75 - 0.004167))
              .faces("<Z")
              .hole(0.015476 / 2)
              .translate((0, 0, 0.004167 - 0.75 + 0.123228))
              .faces("<Z")
              .hole(0.015476 / 2)
              .translate((0, 0, 0.004167 - 0.75 + 0.06399))
              )

result = assembly.val().exportStl("CoT_RS.stl")