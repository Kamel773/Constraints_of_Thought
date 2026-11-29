import cadquery as cq

# Dimensions
total_length = 1.5
width = 0.52105
height = 0.15789

# Semi-circle params
extra = 0.067116
diameter = 0.5 * total_length + 2 * extra  # approx 1.701232
radius = diameter / 2

# Build the box (rectangular prism)
prism = cq.Workplane("XY").box(total_length, width, height, centered=(True, True, False))

# Semi-circle profile: draw it on the XZ plane, at the center of one long (length) face
center_y = width / 2  # center of the right long face (positive Y)
center_z = height / 2
center_x = 0

# Draw the semi-circle (arc), flat side facing in - so arc from left to right
# The arc will start at (center_x - radius, center_z), go through (center_x, center_z + radius), end at (center_x + radius, center_z)

semi_circle = (
    cq.Workplane("XZ")
    .center(center_x, center_z)
    .moveTo(-radius, 0)
    .threePointArc((0, radius), (radius, 0))
    .close()
    .extrude(width + 2 * 0.01)  # extrude a bit more to ensure through cut
)

# Position the semi-circle cut
semi_circle = semi_circle.translate((0, center_y + 0.01, 0))  # slightly outside the face

# Subtract the semi-circle from the box
result = prism.cut(semi_circle)

# Export as STL
result.val().exportStl("ToT.stl")