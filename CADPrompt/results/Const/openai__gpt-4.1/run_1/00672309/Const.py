import cadquery as cq

# Step 1: Create the main solid by generating a short cylinder
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2
main_cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Step 2: Add a central hole by subtracting a coaxial cylinder
hole_diameter = 0.748126
hole_radius = hole_diameter / 2
hole = cq.Workplane("XY").circle(hole_radius).extrude(cyl_height)
main_cyl_with_hole = main_cyl.cut(hole)

# Step 3: Create a rectangular channel
channel_length = 0.188827
channel_width = cyl_diameter / 2
channel_height = cyl_height
# The channel is a box (rectangular prism)
channel = cq.Workplane("XY").box(channel_length, channel_width, channel_height, centered=(True, True, False))

# Step 4: Position the channel tangent to the cylinder's outer edge, with padding
padding = 0.142454
# The front face of the channel (along +X) should be at distance (cyl_radius + padding) from the cylinder center
# Since box is centered in X, its center is at (channel_length/2) from its face
# Therefore, the channel center X = cyl_radius + padding + channel_length/2
channel_center_x = cyl_radius + padding + (channel_length/2)
# Channel is centered in Y, and rests on Z=0 (aligned with base of cylinder)
channel = channel.translate((channel_center_x, 0, 0))

# Step 5: Fuse the channel to the cylinder-with-hole
result = main_cyl_with_hole.union(channel)

# Export to STL
result.val().exportStl("Const.stl")