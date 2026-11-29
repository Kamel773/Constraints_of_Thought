import cadquery as cq

# Parameters
cyl_height = 0.6
cyl_diameter = 1.498046
hole_diameter = 0.748126
channel_length = 0.188827
channel_width = cyl_diameter / 2  # Approximately half the cylinder diameter
channel_depth = cyl_height
channel_padding = 0.142454

# Step 1: Create the main cylinder
result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Cut the central hole
result = result.faces("<Z").workplane().hole(hole_diameter, cyl_height)

# Step 3: Create the rectangular channel
# The channel is a rectangular prism attached to the outer edge, positioned with padding
channel_x = (cyl_diameter / 2) + channel_padding + (channel_length / 2)
channel = (
    cq.Workplane("XY")
    .center(channel_x, 0)
    .box(channel_length, channel_width, channel_depth, centered=(True, True, False))
)

# Step 4: Combine the channel with the main body
final = result.union(channel)

# Export to STL
final.val().exportStl("CoT_RS.stl")
