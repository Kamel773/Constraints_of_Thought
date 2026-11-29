import cadquery as cq

# Parameters
cyl_diameter = 1.498046
cyl_height = 0.6
hole_diameter = 0.748126
channel_length = 0.188827
channel_depth = cyl_height
channel_width = cyl_diameter / 2
channel_padding = 0.142454

# Base cylinder
result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Center hole
result = result.faces(">Z").workplane().hole(hole_diameter, cyl_height)

# Channel: position at edge with padding
offset_from_center = (cyl_diameter / 2) + channel_padding + (channel_length / 2)
channel_center_y = 0  # Centered on Y
channel_center_x = offset_from_center

# Create the channel solid
channel = (
    cq.Workplane("XY")
    .center(channel_center_x, channel_center_y)
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)

# Union the channel to the main part
result = result.union(channel)

# Export
result.val().exportStl("MCTS_with_CoT.stl")