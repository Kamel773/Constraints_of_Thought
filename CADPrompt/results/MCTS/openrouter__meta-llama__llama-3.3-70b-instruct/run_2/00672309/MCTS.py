from cadquery import cq

# Step 1: Create a cylinder with a height of 0.6 units and a diameter of approximately 1.498046 units.
result = cq.Workplane("XY").cylinder(0.6, 0.749023)

# Step 2: Create a circular hole through the center of the cylinder with a diameter of approximately 0.748126 units and a height of 0.6 units.
result = result.faces(">Z").hole(0.374063)

# Step 3: Attach a small rectangular channel to the outer edge of the cylinder, with a length of 0.188827 units, a width approximately equal to half the diameter of the cylinder, and a depth equal to the height of the cylinder.
channel_width = 0.749023 / 2
channel_length = 0.188827
channel_depth = 0.6
padding = 0.142454
channel = cq.Workplane("XY").rect(channel_length, channel_width).extrude(channel_depth)
result = result.union(channel.translate((0.749023/2 + padding, 0, 0)))

# Export the result as an STL file
result.val().exportStl("MCTS.stl")