import cadquery as cq

# Dimensions
cyl_diameter = 1.498046
cyl_height = 0.6
hole_diameter = 0.748126
channel_length = 0.188827
channel_width = cyl_diameter / 2  # 0.749023
channel_depth = cyl_height
channel_padding = 0.142454

# 1. Create base cylinder
part = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# 2. Cut center hole
part = part.faces("<Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diameter)

# 3. Attach rectangular channel to the outer edge with padding
# The rectangle is positioned tangent to the cylinder, with 'channel_padding' between the cylinder's OD and the rectangle.
# Place rectangle along X+, at y=0, and z=0, with its long side (length) along X, width along Y, and depth along Z.

# Calculate X position for rectangle center:
# From center: (cyl_diameter / 2) + (channel_padding) + (channel_length / 2)
channel_x = (cyl_diameter / 2) + channel_padding + (channel_length / 2)

# Center the channel in Z
channel_z = cyl_height / 2

# Rectangle will be extruded symmetrically in Z, so shift workplane to bottom face and extrude upwards.
channel = (
    cq.Workplane("XY")
    .center(channel_x, 0)
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)

# Combine channel with main part
part = part.union(channel)

# Export to STL
part.val().exportStl("MCTS.stl")