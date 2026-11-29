from cadquery import cq

cylinder = cq.Workplane("XY").cylinder(0.749023, 0.6)
hole = cq.Workplane("XY").cylinder(0.374063, 0.6)
cylinder = cylinder.cut(hole)
channel_length = 0.188827
channel_width = 0.749023 / 2
channel_depth = 0.6
padding = 0.142454
cylinder = cylinder.faces(">Z").fillet(0.1)
top_face = cylinder.faces(">X").val()
cylinder = (cq.Workplane("XY").moveTo(-0.749023/2 + padding, 0).rect(channel_length, channel_width).extrude(channel_depth))
result = cylinder.val().exportStl("CoT.stl")