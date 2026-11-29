from cadquery import cq

cq.UnitSystem = 'mm'

# Step 1: Create a cylinder with specified dimensions
height = 0.6
radius = 1.498046 / 2
cylinder = cq.Workplane('XY').cylinder(radius, height)

# Step 2: Create a circular hole through the center of the cylinder
hole_radius = 0.748126 / 2
hole = cq.Workplane('XY').cylinder(hole_radius, height)

# Step 3: Calculate the width of the rectangular channel
channel_width = radius

# Step 4: Create a small rectangular channel attached to the cylinder
channel_length = 0.188827
channel_depth = height
channel_padding = 0.142454
channel = (
    cq.Workplane('XY')
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
    .translate([radius - channel_width / 2 - channel_padding, 0, 0])
)

# Step 5: Combine the cylinder, hole, and channel into a single object
result = (cylinder - hole) + channel
result.val().exportStl("Const.stl")