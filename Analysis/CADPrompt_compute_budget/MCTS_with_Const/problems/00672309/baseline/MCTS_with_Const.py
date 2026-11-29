import cadquery as cq

# Parameters
cyl_diam = 1.498046
cyl_height = 0.6
hole_diam = 0.748126
channel_length = 0.188827
channel_width = cyl_diam / 2
channel_depth = cyl_height
channel_padding = 0.142454

# Base cylinder
result = cq.Workplane('XY').circle(cyl_diam/2).extrude(cyl_height)

# Central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diam)

# Channel position: tangent to cylinder with padding
channel_x = (cyl_diam / 2) + channel_padding + (channel_length / 2)
channel_y = 0
channel_z = cyl_height / 2

# Channel as a box
channel = (cq.Workplane('XY')
    .center(channel_x, channel_y)
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)

# Union channel to cylinder
result = result.union(channel)

# Export STL
result.val().exportStl("MCTS_with_Const.stl")