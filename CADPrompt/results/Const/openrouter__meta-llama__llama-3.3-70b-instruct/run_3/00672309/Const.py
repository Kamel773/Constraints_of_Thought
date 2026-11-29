from cadquery import cq

# Step 1: Create a cylindrical object with specified dimensions
height = 0.6
radius = 1.498046 / 2
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

cylinder = cylinder.faces("+Z").fillet(0.01)

# Step 2: Create a circular hole through the center of the cylinder
hole_radius = 0.748126 / 2
hole = cq.Workplane("XY").circle(hole_radius).extrude(height)

# Step 3: Calculate the width of the rectangular channel
channel_width = radius

# Step 4: Create a small rectangular channel attached to the outer edge of the cylinder
channel_length = 0.188827
channel_depth = height
channel_padding = 0.142454
channel = (
    cq.Workplane("XY")
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)
channel = channel.translate((radius - channel_width / 2 - channel_padding, 0, 0))

# Step 5: Combine the cylinder, hole, and channel into a single object
result = cylinder.cut(hole).union(channel)

result.val().exportStl("Const.stl")