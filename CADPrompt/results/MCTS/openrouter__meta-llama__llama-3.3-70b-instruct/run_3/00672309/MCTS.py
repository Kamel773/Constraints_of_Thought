from cadquery import cq

cylinder = cq.Workplane("XY").circle(0.749023).extrude(0.6)
hole = cq.Workplane("XY").circle(0.374063).extrude(0.6)
cylinder_with_hole = cylinder.cut(hole)
channel_width = 0.749023
channel = cq.Workplane("XY").rect(channel_width, 0.188827).extrude(0.6)
assembly = cylinder_with_hole.union(channel.translate((0.749023/2 + 0.142454, 0, 0)))
result = assembly.val().exportStl("MCTS.stl")