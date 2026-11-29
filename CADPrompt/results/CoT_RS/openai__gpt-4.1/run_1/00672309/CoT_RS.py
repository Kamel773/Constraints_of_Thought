import cadquery as cq

# Parameters
d_cyl = 1.498046       # Diameter of cylinder
h_cyl = 0.6            # Height of cylinder
d_hole = 0.748126      # Diameter of central hole
channel_length = 0.188827
channel_width = d_cyl / 2  # Width of channel
channel_depth = h_cyl      # Height/depth of channel
channel_padding = 0.142454

# 1. Create base cylinder
result = cq.Workplane("XY").circle(d_cyl/2).extrude(h_cyl)

# 2. Make central hole
result = result.faces("<Z").workplane().hole(d_hole, h_cyl)

# 3. Attach rectangular channel to outer edge with padding
#    Channel is a box attached tangentially to the cylinder
#    The center of the channel should be:
#      - Aligned with the cylinder's side (radially)
#      - Offset outwards by (d_cyl/2 + channel_length/2 + channel_padding)
channel_offset = (d_cyl/2) + (channel_length/2) + channel_padding
# Center of box at (channel_offset, 0, h_cyl/2)
channel = (
    cq.Workplane("XY")
    .center(channel_offset, 0)
    .box(channel_length, channel_width, channel_depth, centered=(True, True, False))
)

# 4. Combine with main object
result = result.union(channel)

# 5. Export
result.val().exportStl("CoT_RS.stl")