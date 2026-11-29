import cadquery as cq

# Parameters
cyl_dia = 1.498046
cyl_height = 0.6
hole_dia = 0.748126
channel_length = 0.188827
channel_width = cyl_dia / 2  # approx 0.749023
channel_depth = cyl_height
channel_padding = 0.142454

# 1. Create main cylinder
result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)

# 2. Cut central hole
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(hole_dia, depth=cyl_height)

# 3. Attach rectangular channel to outer edge with padding
y_offset = 0  # Centered vertically
# The rectangle's X position is: from cylinder center, move (cyl_dia/2 + channel_padding + channel_length/2) in +X
offset = (cyl_dia / 2) + channel_padding + (channel_length / 2)
channel = (
    cq.Workplane("XY")
    .center(offset, y_offset)
    .box(channel_length, channel_width, channel_depth, centered=(True, True, False))
)
# Align base of channel with base of cylinder
result = result.union(channel)

result.val().exportStl("MCTS_with_CoT.stl")