from cadquery import cq

cylinder = (cq.Workplane("XY")
             .circle(0.75)
             .extrude(0.6)
             .faces(">Z")
             .shell(-0.075)
             )

result = cylinder.translate((0, 0, -0.3))
result.val().exportStl("CoT.stl")