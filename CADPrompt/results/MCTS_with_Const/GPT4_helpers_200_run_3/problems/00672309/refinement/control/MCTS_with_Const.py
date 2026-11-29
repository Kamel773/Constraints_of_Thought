import cadquery as cq
cyl_dia = 1.498046
cyl_height = 0.6
hole_dia = 0.748126
channel_length = 0.188827
padding = 0.142454
channel_width = cyl_dia / 2
channel_depth = cyl_height
result = cq.Workplane('XY').circle(cyl_dia / 2).extrude(cyl_height)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_dia)
channel_x = (cyl_dia / 2) + padding + (channel_length / 2)
channel_y = 0
channel = cq.Workplane('XY').transformed(offset=(channel_x, channel_y, channel_depth / 2)).box(channel_length, channel_width, channel_depth, centered=(True, True, True))
result = result.union(channel)
result.val().exportStl("MCTS_with_Const.stl")