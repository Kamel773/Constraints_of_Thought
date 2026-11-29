import cadquery as cq

# Dimensions
cyl_diam = 1.498046
cyl_height = 0.6
hole_diam = 0.748126
channel_length = 0.188827
channel_width = cyl_diam / 2
channel_depth = cyl_height
channel_padding = 0.142454

# Create the main cylinder
cylinder = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)

# Cut the center hole
cylinder = cylinder.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diam, depth=cyl_height)

# Channel position: offset from the outer edge by channel_padding
channel_x = (cyl_diam / 2) + (channel_length / 2) + channel_padding

# Create the channel as a box and union it to the cylinder
channel = (
    cq.Workplane("XY")
    .transformed(offset=(channel_x, 0, cyl_height / 2))
    .box(channel_length, channel_width, channel_depth, centered=(True, True, True))
)

# Combine cylinder and channel
final_obj = cylinder.union(channel)

# Export to STL
final_obj.val().exportStl("ToT.stl")