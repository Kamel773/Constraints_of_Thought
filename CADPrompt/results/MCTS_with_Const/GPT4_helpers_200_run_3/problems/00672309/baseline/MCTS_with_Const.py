import cadquery as cq
# Dimensions
cyl_dia = 1.498046
cyl_height = 0.6
hole_dia = 0.748126
channel_length = 0.188827
padding = 0.142454
channel_width = cyl_dia / 2
channel_depth = cyl_height
# Create base cylinder
result = cq.Workplane('XY').circle(cyl_dia / 2).extrude(cyl_height)
# Cut center hole
result = result.faces('>Z').workplane().hole(hole_dia, depth=cyl_height)
# Position channel on outer edge with padding
channel_x = (cyl_dia / 2) + padding + (channel_length / 2)
channel_y = 0
# Channel is rectangular: length (radial), width (tangential), depth (vertical)
channel = (cq.Workplane('XY')
    .transformed(offset=(channel_x, channel_y, channel_depth / 2))
    .box(channel_length, channel_width, channel_depth, centered=(True, True, True)))
# Union channel to cylinder
result = result.union(channel)
# Export
result.val().exportStl("MCTS_with_Const.stl")