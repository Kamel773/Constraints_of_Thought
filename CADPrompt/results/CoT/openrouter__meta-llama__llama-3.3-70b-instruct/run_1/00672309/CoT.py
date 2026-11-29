from cadquery import cq

cylinder = (cq.Workplane("XY")
               .circle(0.749023)
               .extrude(0.6)
               .faces(">Z")
               .hole(0.374063)
               )

cylinder = cylinder.faces("<Z").hole(0.374063)

cylinder = cylinder.faces(">Z").hole(0.374063)

channel = (cq.Workplane("XY")
             .rect(0.094414, 0.749023)
             .extrude(0.6)
             .translate((0.749023/2 + 0.071227, 0, 0))
             )

result = cylinder.union(channel)
result.val().exportStl("CoT.stl")