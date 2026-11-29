from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.749023).extrude(0.6)
hole = cq.Workplane("XY").circle(0.374063).extrude(0.6)
cylinder_with_hole = cylinder.cut(hole)
channel_width = 0.749023 / 2
channel = cq.Workplane("XY").rect(channel_width, 0.188827).extrude(0.6)
final_object = cylinder_with_hole.faces("<Z").fillet(0.1).faces(">Z").fillet(0.1)
final_object = final_object.union(channel.translate([(0.749023 / 2) + 0.142454, 0, 0]))
final_object.val().exportStl("CoT_RS.stl")