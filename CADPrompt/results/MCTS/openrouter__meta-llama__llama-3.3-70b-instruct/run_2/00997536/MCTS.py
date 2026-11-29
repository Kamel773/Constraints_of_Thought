from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.494096)
              .extrude(0.75)
              )

cylinder_with_hole = (cylinder
                         .faces(">Z")
                         .workplane()
                         .polygon(8, 0.39718)
                         .cutThruAll()
                         )

cylinder_with_hole.val().exportStl("MCTS.stl")