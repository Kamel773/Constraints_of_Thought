import cadquery as cq
# Define the dimensions
height = 0.6
diameter = 1.498046
hole_diameter = 0.748126
channel_length = 0.188827
channel_width = diameter / 2
channel_depth = height
padding = 0.142454
# Create the cylinder
result = cq.Workplane('XY').circle(diameter / 2).extrude(height)
# Create the hole
hole = cq.Workplane('XY').circle(hole_diameter / 2).extrude(height)
# Subtract the hole from the cylinder
result = result.cut(hole)
# Create the channel
channel = cq.Workplane('XY').rect(channel_length, channel_width).extrude(channel_depth)
# Position the channel
channel = channel.translate((diameter / 2 + padding, 0, 0))
# Attach the channel to the cylinder
result = result.union(channel)
# Export the result
result.val().exportStl("MCTS_with_CoT.stl")