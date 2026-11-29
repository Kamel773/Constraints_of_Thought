import cadquery as cq

# Dimensions
cyl_height = 0.6
cyl_diam = 1.498046
hole_diam = 0.748126
channel_length = 0.188827
channel_width = cyl_diam / 2  # ~0.749023
channel_depth = cyl_height
channel_padding = 0.142454

# Main cylinder
result = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)

# Center hole
result = result.faces('>Z').workplane().hole(hole_diam, depth=cyl_height)

# Attach rectangular channel
offset = (cyl_diam / 2) + channel_padding + (channel_length / 2)  # from cylinder center to channel center
channel = (
    cq.Workplane("XY")
    .center(offset, 0)
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)

# Combine cylinder and channel
result = result.union(channel)

# Export to STL
result.val().exportStl("ToT.stl")