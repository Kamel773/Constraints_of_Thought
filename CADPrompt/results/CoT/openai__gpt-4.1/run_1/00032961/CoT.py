import cadquery as cq

# Parameters
total_length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357

# Calculate radii for the semi-circular ends
radius = width / 2
rect_length = total_length - 2 * radius

# Create the base shape: rectangle with semi-circular ends
# Start by sketching on the XY plane
plate = (
    cq.Workplane("XY")
    .moveTo(-rect_length/2, 0)
    .rect(rect_length, width, centered=False)
    .end()
    # Left semi-circle
    .moveTo(-rect_length/2, 0)
    .threePointArc((-rect_length/2, radius), (-rect_length/2 + radius, radius))
    .lineTo(rect_length/2 - radius, radius)
    # Right semi-circle
    .threePointArc((rect_length/2, radius), (rect_length/2, 0))
    .lineTo(rect_length/2, -radius)
    .threePointArc((rect_length/2, -radius), (rect_length/2 - radius, -radius))
    .lineTo(-rect_length/2 + radius, -radius)
    .threePointArc((-rect_length/2, -radius), (-rect_length/2, 0))
    .close()
    .extrude(thickness)
)

# Positions for the holes (center of each semi-circular end)
hole_offset = rect_length / 2
hole_positions = [(-hole_offset, 0), (hole_offset, 0)]

# Add the holes
result = (
    plate
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("CoT.stl")
