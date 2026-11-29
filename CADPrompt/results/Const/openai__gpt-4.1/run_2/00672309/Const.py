import cadquery as cq

# Step 1: Create the main cylinder
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Step 2: Create the central hole
hole_diameter = 0.748126
hole_radius = hole_diameter / 2
hole = cq.Workplane("XY").circle(hole_radius).extrude(cyl_height)

# Step 3: Subtract the central hole from the cylinder
hollow_cylinder = cylinder.cut(hole)

# Step 4: Define the rectangular channel
channel_length = 0.188827
channel_width = cyl_diameter / 2  # 0.749023
channel_height = cyl_height

# Step 5: Position the channel tangent to the cylinder, with a padding of 0.142454
padding = 0.142454
# The channel's inner face is padding away from the cylinder's outer surface.
# Its total offset from the center is: cyl_radius + padding + channel_length/2
channel_offset = cyl_radius + padding + channel_length / 2
channel = (
    cq.Workplane("XY")
    .box(channel_length, channel_width, channel_height, combine=False)
    .translate((channel_offset, 0, channel_height/2))
)

# Step 6: Fuse the channel with the hollow cylinder
final_object = hollow_cylinder.union(channel)

# Export the result
final_object.val().exportStl("Const.stl")