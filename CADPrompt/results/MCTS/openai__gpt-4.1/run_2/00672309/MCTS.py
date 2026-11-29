import cadquery as cq

# Dimensions
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2
hole_diameter = 0.748126
hole_radius = hole_diameter / 2

# Channel parameters
channel_length = 0.188827
channel_width = cyl_diameter / 2  # 0.749023
channel_depth = cyl_height
channel_padding = 0.142454  # Padding from cylinder outer edge to channel inner face

# Create base cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Cut the central hole
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Calculate channel position:
# The inner face of the channel is 'channel_padding' from the outer edge,
# so the center of the channel is at:
# offset = (cyl_radius + (cyl_radius - channel_padding - channel_width/2)) = cyl_radius - channel_padding - channel_width/2
channel_center_x = cyl_radius - channel_padding - channel_width/2
channel_center_y = 0
channel_center_z = channel_depth / 2

# Create the channel as a box and union it to the cylinder
channel = (
    cq.Workplane("XY")
    .center(channel_center_x, channel_center_y)
    .box(channel_width, channel_length, channel_depth, centered=(True, True, False))
)

# Union channel to main body
result = result.union(channel)

# Export as STL
result.val().exportStl("MCTS.stl")