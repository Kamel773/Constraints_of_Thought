import cadquery as cq

# Cylinder parameters
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2

# Hole parameters
hole_diameter = 0.748126
hole_radius = hole_diameter / 2

# Channel parameters
channel_length = 0.188827  # along X
channel_width = cyl_diameter / 2  # 0.749023
channel_height = cyl_height
channel_padding = 0.142454  # gap from cylinder edge

# Create main cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Cut the center hole
result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diameter)

# Position channel
# The channel is tangent to the outer edge, with a gap (padding)
# Compute offset from center to channel center along X:
# Distance from cylinder center to channel inner face: cyl_radius + channel_padding
# To get to channel center: add half the channel length
channel_offset_x = cyl_radius + channel_padding + channel_length / 2

# The channel is centered in Y (width direction) and Z (height)
# Create the channel as a box and union it to the cylinder
channel = (
    cq.Workplane("XY")
    .box(channel_length, channel_width, channel_height, centered=(True, True, False))
    .translate((channel_offset_x, 0, 0))
)

# Align the channel base with cylinder base (Z=0)
result = result.union(channel)

# Export the result
result.val().exportStl("MCTS.stl")