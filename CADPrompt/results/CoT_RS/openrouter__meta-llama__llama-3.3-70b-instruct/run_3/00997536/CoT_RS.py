from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.494096)
              .extrude(0.75)
              )

octagon = (cq.Workplane("XY")
             .polygon(8, 0.39718)
             .extrude(-0.75, combine=False)
             )

result = cylinder.cut(octagon)

result.val().exportStl("CoT_RS.stl")