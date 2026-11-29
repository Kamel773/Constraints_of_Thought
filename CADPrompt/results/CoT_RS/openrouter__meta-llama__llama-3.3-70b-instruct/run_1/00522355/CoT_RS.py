from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.266827)
              .extrude(0.75)
              .faces(">Z")
              .fillet(0.017308)
              )

circle_bottom = (cq.Workplane("XY")
                 .circle(0.266827)
                 .extrude(0.001)
                 )

cylinder_with_bottom = cylinder.union(circle_bottom)

tiny_hole = (cq.Workplane("XY")
             .circle(0.045072)
             .extrude(-0.034616)
             )

cylinder_with_hole = cylinder_with_bottom.cut(tiny_hole)

cylinder_with_hole.val().exportStl("CoT_RS.stl")