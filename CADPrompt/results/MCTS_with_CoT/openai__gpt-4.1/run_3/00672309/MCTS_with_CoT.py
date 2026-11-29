import cadquery as cq

# Parameters
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2
hole_diameter = 0.748126
hole_radius = hole_diameter / 2

channel_length = 0.188827
channel_width = cyl_diameter / 2  # 0.749023
channel_height = cyl_height
channel_padding = 0.142454

# Base cylinder
result = cq.Workplane('XY').circle(cyl_radius).extrude(cyl_height)

# Cut central hole
result = result.faces('>Z').workplane(centerOption="CenterOfMass").hole(hole_diameter, depth=cyl_height)

# Compute position for channel
# The channel is attached to the outer edge with a gap (padding) of 0.142454 units
# So, the channel's near face is offset from the cylinder's edge by channel_padding
# Place the channel along the X axis (to the right of the cylinder)

# The X center of the channel block is:
# (cyl_radius) + channel_padding + (channel_length/2)
channel_x = cyl_radius + channel_padding + (channel_length / 2)

# The channel is centered in Y with respect to the cylinder
# Channel is same height as cylinder, bottom faces aligned with base
channel = (
    cq.Workplane('XY')
    .center(channel_x, 0)
    .box(channel_length, channel_width, channel_height, combine=False)
)

# Fuse channel to main body
result = result.union(channel)

# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")