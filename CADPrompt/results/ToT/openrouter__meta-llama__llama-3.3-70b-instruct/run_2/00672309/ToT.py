from cadquery import cq

cylinder = (cq.Workplane("XY")
             .circle(0.749023 / 2)
             .extrude(0.6)
             )

cylinder_with_hole = (cylinder
                         .faces(">Z")
                         .circle(0.374063 / 2)
                         .extrude(-0.6)
                         )

channel_width = 0.749023 / 2
channel = (cq.Workplane("XY")
           .rect(channel_width, 0.188827)
           .extrude(0.6)
           .translate([(0.749023 / 2) + 0.142454 - channel_width / 2, 0, 0])
           )

result = cylinder_with_hole.union(channel)
result.val().exportStl("ToT.stl")