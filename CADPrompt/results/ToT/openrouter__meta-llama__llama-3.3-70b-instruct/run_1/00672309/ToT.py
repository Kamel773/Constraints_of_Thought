from cadquery import cq

cq = cq
# Create a workplane at z=0
workplane = cq.Workplane("XY")

# Create the main cylinder
main_cylinder = workplane.circle(0.749023).extrude(0.6)

# Create a hole through the center of the cylinder
hole = workplane.circle(0.374063).extrude(0.6)

# Subtract the hole from the main cylinder
cylinder_with_hole = main_cylinder - hole

# Calculate the dimensions for the channel
channel_length = 0.188827
channel_width = 0.749023 / 2
channel_depth = 0.6
channel_padding = 0.142454

# Create the channel
channel = workplane.rect(channel_length, channel_width).extrude(channel_depth)

# Position the channel at the edge of the cylinder with some padding
channel = channel.translate([(0.749023 / 2) + channel_padding, 0, 0])

# Attach the channel to the cylinder
result = cylinder_with_hole.union(channel)

# Export the result to an STL file
result.val().exportStl("ToT.stl")