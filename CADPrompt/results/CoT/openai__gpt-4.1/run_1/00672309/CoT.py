import cadquery as cq

# Step 1: Create the base cylinder
cyl_height = 0.6
diameter = 1.498046
radius = diameter / 2

cylinder = cq.Workplane("XY").circle(radius).extrude(cyl_height)

# Step 2: Cut the central hole
hole_diameter = 0.748126
hole_radius = hole_diameter / 2
cylinder = cylinder.faces("<Z").workplane().hole(hole_diameter, depth=cyl_height)

# Step 3: Attach the rectangular channel
channel_length = 0.188827
channel_width = diameter / 2  # approximately half the cylinder diameter
channel_depth = cyl_height
padding = 0.142454

# The channel is to be attached to the outer edge with a padding from the edge.
# Calculate the position for the channel center:
# Distance from cylinder center to outer edge: radius
# Add half the channel length and subtract the padding to align properly
channel_center_x = radius + (channel_length / 2) - padding

# Corrected: The 'center' keyword argument for box should be a bool or tuple of bools, not a tuple of bool/None.
# Let's use center=(True, True, False) or center=False for default. (False, False, False) is also valid. The issue is a mismatch with CadQuery's API.
# In CadQuery, box(length, width, height, centered=(bool, bool, bool)).
# So, pass 'centered' instead of 'center'.

channel = (
    cq.Workplane("XY")
    .box(channel_length, channel_width, channel_depth, 
         centered=(True, True, False))
    .translate((channel_center_x, 0, 0))
)

# Step 4: Combine the channel with the cylinder
result = cylinder.union(channel)

# Export the result as STL
result.val().exportStl("CoT.stl")