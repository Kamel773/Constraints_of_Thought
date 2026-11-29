import cadquery as cq

# Step 1: Create the main cylinder
cylinder_height = 0.6
cylinder_diameter = 1.498046
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Step 2: Cut the central hole
hole_diameter = 0.748126
cylinder = cylinder.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Step 3: Create the rectangular channel
channel_length = 0.188827
channel_depth = cylinder_height
channel_width = cylinder_diameter / 2
padding = 0.142454

# Compute the channel's X position:
# The channel sits outside the cylinder, but with a padding from the edge.
# The channel's inner face is cylinder_radius + padding; its center is at (cylinder_radius + padding + channel_length/2)
cylinder_radius = cylinder_diameter / 2
channel_center_x = cylinder_radius + padding + channel_length / 2

# Position the channel on the Y axis (centered)
# FIX: Remove the 'center' keyword argument, use positional arguments instead.
channel = (
    cq.Workplane("XY")
    .box(channel_length, channel_width, channel_depth, True)  # Centered in XY, not Z
    .translate((channel_center_x, 0, channel_depth / 2))     # Move up to sit on XY plane
)

# Step 4: Combine the channel with the cylinder
result = cylinder.union(channel)

# Step 5: Export as STL
result.val().exportStl("CoT.stl")
