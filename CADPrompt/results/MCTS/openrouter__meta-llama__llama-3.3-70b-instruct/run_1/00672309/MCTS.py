from cadquery import cq

# Create a cylinder with a height of 0.6 units and a diameter of approximately 1.498046 units.
result = cq.Workplane("XY").circle(0.749023).extrude(0.6)

# Create a circular hole through the center of the cylinder with a diameter of approximately 0.748126 units and a height of 0.6 units.
result = result.faces("<Z").workplane().circle(0.374063).extrude(-0.6)

# Create a small rectangular channel with a length of 0.188827 units, a width approximately equal to half the diameter of the cylinder, and a depth equal to the height of the cylinder, then position it with a small padding of approximately 0.142454 units from the edge of the cylinder.
channel_width = 0.749023 / 2
channel_length = 0.188827
padding = 0.142454
result = result.faces(">Z").workplane().rect(channel_length, channel_width).extrude(0.6).translate((0.749023/2 + padding - channel_width/2,0,0))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")