from cadquery import cq

cylinder = (cq.Workplane("XY")
              .circle(0.475)
              .extrude(0.475)
           )

rectangle = (cq.Workplane("XY")
                .rect(0.76, 0.7)
                .extrude(0.0275)
                .translate((0, 0, 0.475 - 0.0275/2))
           )

extruded_rectangle = (rectangle
                         .faces("<Z")
                         .workplane()
                         .rect(0.76, 0.7)
                         .extrude(-0.2375)
                    )

result = cylinder.union(extruded_rectangle)
result.val().exportStl("CoT.stl")