import cadquery as cq

# Step 1: Create the main short cylinder as the base body
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2.0
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Step 2: Create a central hole through the cylinder
hole_diameter = 0.748126
hole_radius = hole_diameter / 2.0
hole = (
    cq.Workplane("XY")
    .circle(hole_radius)
    .extrude(cyl_height)
)

# Step 3: Subtract the hole from the cylinder to make it hollow
body = cylinder.cut(hole)

# Step 4: Create a small rectangular channel to attach to the cylinder's outer edge
channel_length = 0.188827  # Along X (radially outward)
channel_width = cyl_diameter / 2.0  # Along Y
channel_height = cyl_height  # Along Z

# Step 5: Position the channel tangent to the cylinder, with 0.142454 padding from the edge
padding = 0.142454
# The channel's inner face is parallel to cylinder's outer surface, and offset by 'padding'
# The distance from the cylinder center to the channel's inner face is cyl_radius + padding
# The channel's center X position is:
# center_x = (cyl_radius + padding) + (channel_length / 2)
channel_center_x = (cyl_radius + padding) + (channel_length / 2.0)
channel_center_y = 0  # Aligned with cylinder center
channel_center_z = cyl_height / 2.0  # Centered in Z

channel = (
    cq.Workplane("XY")
    .transformed(offset=(channel_center_x, channel_center_y, channel_center_z - channel_height/2.0))
    .box(channel_length, channel_width, channel_height, centered=(True, True, False))
)

# Step 6: Union the channel to the main hollow cylinder
total = body.union(channel)

# Export the object as STL
total.val().exportStl("Const.stl")