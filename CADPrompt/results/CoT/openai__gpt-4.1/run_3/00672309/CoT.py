import cadquery as cq

# Step 1: Create the main cylinder
cylinder_diameter = 1.498046
cylinder_height = 0.6
main_cyl = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(cylinder_height)

# Step 2: Cut the central hole
hole_diameter = 0.748126
main_cyl = main_cyl.faces("<Z").workplane() \
    .hole(hole_diameter, depth=cylinder_height)

# Step 3: Attach the rectangular channel to the side
channel_length = 0.188827
channel_depth = cylinder_height
channel_width = cylinder_diameter / 2
channel_padding = 0.142454

# The rectangle is attached to the outer edge, offset by the padding
# Channel's center X position:
channel_center_x = (cylinder_diameter / 2) + (channel_length / 2) + channel_padding
channel_center_y = 0

channel = (
    cq.Workplane("XY")
    .center(channel_center_x, channel_center_y)
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)

# Step 4: Combine the main cylinder and the channel
final_obj = main_cyl.union(channel)

# Step 5: Export as STL
final_obj.val().exportStl("CoT.stl")
