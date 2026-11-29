import cadquery as cq
# Dimensions
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2.0
hole_diameter = 0.748126
hole_radius = hole_diameter / 2.0
channel_length = 0.188827
channel_depth = cyl_height
channel_width = cyl_diameter / 2.0
channel_padding = 0.142454
# Create base cylinder
result = cq.Workplane('XY').circle(cyl_radius).extrude(cyl_height)
# Cut center hole
result = result.faces('>Z').workplane().hole(hole_diameter, depth=cyl_height)
# Calculate channel positioning
channel_x = cyl_radius + channel_padding + channel_length / 2.0
# Attach rectangular channel
channel = (
    cq.Workplane('XY')
    .center(channel_x, 0)
    .box(channel_length, channel_width, channel_depth, centered=(True, True, False))
)
result = result.union(channel)
result.val().exportStl("MCTS_with_Const.stl")