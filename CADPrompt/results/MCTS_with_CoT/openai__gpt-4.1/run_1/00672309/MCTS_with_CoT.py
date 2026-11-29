import cadquery as cq

# Dimensions
cyl_diam = 1.498046
cyl_height = 0.6
hole_diam = 0.748126
channel_length = 0.188827
channel_width = cyl_diam / 2  # 0.749023
channel_height = cyl_height
channel_pad = 0.142454

# Create main cylinder
result = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height)

# Cut central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diam)

# Channel position: Radially, it is offset from cylinder edge by 'channel_pad'
outer_radius = cyl_diam / 2
channel_c2c_from_center = outer_radius + channel_length / 2 + channel_pad

# Place the channel along +X axis
channel_box = cq.Workplane('XY').box(channel_length, channel_width, channel_height, centered=(True, True, False))
# Move channel up by half the height to sit flush with cylinder base
channel_box = channel_box.translate((channel_c2c_from_center, 0, 0))

# Union channel to cylinder
result = result.union(channel_box)

# Export
result.val().exportStl("MCTS_with_CoT.stl")