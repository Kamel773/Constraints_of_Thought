import cadquery as cq

# Step 1: Create the main cylinder
cylinder_diameter = 1.498046
cylinder_height = 0.6

main_cyl = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(cylinder_height)

# Step 2: Cut the central hole
hole_diameter = 0.748126
main_cyl = main_cyl.faces("<Z").workplane().hole(hole_diameter, cylinder_height)

# Step 3: Add the rectangular channel
channel_length = 0.188827
channel_width = cylinder_diameter / 2
channel_height = cylinder_height
edge_padding = 0.142454

# The channel should be placed tangent to the outer edge with padding
# The distance from the center to the channel's near face is:
# distance = (cylinder_diameter / 2) + edge_padding + (channel_length / 2)
channel_offset = (cylinder_diameter / 2) + edge_padding + (channel_length / 2)

# Channel is centered along Y, and extruded along Z
channel = (
    cq.Workplane("XY")
    .center(channel_offset, 0)
    .rect(channel_length, channel_width)
    .extrude(channel_height)
)

# Step 4: Combine the channel with the cylinder
result = main_cyl.union(channel)

# Step 5: Export as STL
result.val().exportStl("CoT_RS.stl")
