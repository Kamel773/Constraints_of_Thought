from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.75)
              .extrude(0.375)
              )

cylinder_with_hole = (cylinder
                         .faces("<Z")
                         .hole(0.09375)
                         )

small_hole1 = (cylinder_with_hole
               .faces("<Z")
               .hole(0.05625)
               .translate((0.24375, 0, 0))
               )

small_hole2 = (small_hole1
                .faces("<Z")
                .hole(0.05625)
                .rotate((0,0,0), (0,0,1), 120)
                .translate((0.24375, 0, 0))
                )

small_hole3 = (small_hole2
                .faces("<Z")
                .hole(0.05625)
                .rotate((0,0,0), (0,0,1), 240)
                .translate((0.24375, 0, 0))
                )

result = small_hole3.val().exportStl("CoT_RS.stl")