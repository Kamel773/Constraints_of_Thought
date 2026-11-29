from cadquery import cq

cq = cq

# Step 1: Create a cylindrical object with specific dimensions
height = 0.6
radius =1.498046 / 2
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Create a circular hole through the center of the cylinder
hole_radius = 0.748126/ 2
hole = cq.Workplane("XY").circle(hole_radius).extrude(height)
cylinder_with_hole = cylinder.cut(hole)

# Step 3: Calculate the width of the rectangular channel
channel_width = 0.5*1.498046

# Step 4: Create a small rectangular channel attached to the outer edge of the cylinder
channel_length = 0.188827
channel_depth = height
padding = 0.142454
channel = (
    cq.Workplane("XY")
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
    .translate((radius + padding - channel_width /2, 0, 0))
)
cylinder_with_channel = cylinder_with_hole.union(channel)

# Export the final object as an STL file
cylinder_with_channel.val().exportStl("Const.stl")