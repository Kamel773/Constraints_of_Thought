import cadquery as cq

cyl_height = 0.6
cyl_diameter = 1.498046
hole_diameter = 0.748126
channel_length = 0.188827
channel_padding = 0.142454
channel_depth = cyl_height
channel_width = cyl_diameter / 2

# Create main cylinder
result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Cut center hole
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, depth=cyl_height)

# Calculate channel position along X axis (to the right of the cylinder)
cyl_radius = cyl_diameter / 2
channel_x = cyl_radius + channel_padding + (channel_length / 2)

# Add rectangular channel
channel = (
    cq.Workplane("XY")
    .center(channel_x, 0)
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)
result = result.union(channel)

result.val().exportStl("MCTS_with_Const.stl")
