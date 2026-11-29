import cadquery as cq

# Parameters
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357

# Calculate positions for sketch
half_length = length / 2
half_width = width / 2
radius = half_width

# Create the base shape with semi-circular ends
brace = (
    cq.Workplane("XY")
    # Draw rectangle between the centers of the semi-circles
    .moveTo(-half_length + radius, -half_width)
    .lineTo(half_length - radius, -half_width)
    .radiusArc((half_length - radius, half_width), radius)
    .lineTo(-half_length + radius, half_width)
    .radiusArc((-half_length + radius, -half_width), radius)
    .close()
    .extrude(thickness)
)

# Hole positions: center of each semi-circular end
hole_offset = half_length - radius
holes = [(-hole_offset, 0), (hole_offset, 0)]

for x, y in holes:
    brace = brace.faces('>Z').workplane().pushPoints([(x, y)]).hole(hole_dia)

# Export as STL
brace.val().exportStl("ToT.stl")