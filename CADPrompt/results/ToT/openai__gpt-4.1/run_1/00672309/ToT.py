import cadquery as cq

# Dimensions
d_cyl = 1.498046   # Cylinder diameter
h_cyl = 0.6        # Cylinder height
d_hole = 0.748126  # Hole diameter
channel_length = 0.188827
channel_depth = h_cyl
channel_width = d_cyl / 2
padding = 0.142454

# Cylinder with hole
cyl = (
    cq.Workplane("XY")
    .circle(d_cyl/2)
    .extrude(h_cyl)
    .faces(">Z").workplane()
    .center(0, 0)
    .hole(d_hole)
)

# Channel position calculations
# Place the channel tangentially with specified padding from the outer edge
channel_x = (d_cyl/2) + padding + (channel_length/2)

# Make channel solid
channel = (
    cq.Workplane("XY")
    .center(channel_x, 0)
    .rect(channel_length, channel_width)
    .extrude(channel_depth)
)

# Combine
result = cyl.union(channel)

# Export STL
result.val().exportStl("ToT.stl")