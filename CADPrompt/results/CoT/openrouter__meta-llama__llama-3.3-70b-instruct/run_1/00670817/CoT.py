from cadquery import cq

cylinder = (cq.Workplane("XY")
             .circle(0.75)
             .extrude(0.113636)
              )

cylinder_with_hole = (cylinder
                        .faces("<Z")
                        .circle(0.369318)
                        .extrude(-0.113636)
                         )

cylinder_with_hole.val().exportStl("CoT.stl")