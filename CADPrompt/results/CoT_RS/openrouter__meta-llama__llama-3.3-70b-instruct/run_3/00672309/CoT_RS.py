from cadquery import cq

# Create a cylinder with a height of 0.6 units and a diameter of approximately 1.498046 units
result = cq.Workplane("XY").circle(0.749023).extrude(0.6)

# Create a circular hole through the center of the cylinder; the hole should have a diameter of approximately 0.748126 units
result = result.faces("<Z").hole(0.374063)

# Attach a small rectangular channel to the outer edge of the cylinder
channel_width = 0.749023 / 2
channel_length = 0.188827
channel_depth = 0.6
padding = 0.142454
result = result.faces(">Z").fillet(0.1).faces("<Z").workplane().moveTo(0.749023 / 2 - channel_width / 2 - padding, 0).rect(channel_width, channel_length).extrude(channel_depth)

# Save the output with.val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")