import cadquery as cq

# Parameters
total_length = 1.49973
width = 0.16071
radius = width / 2  # Each semi-circular end has this radius
thickness = 0.05357
hole_diameter = 0.080357

# Centers for the semi-circular ends
left_center = (0, 0)
right_center = (total_length, 0)

# Start a 2D sketch
result = (
    cq.Workplane("XY")
    # Draw left semi-circle
    .moveTo(left_center[0], left_center[1])
    .radiusArc((left_center[0], left_center[1] + radius), radius)
    .radiusArc((left_center[0], left_center[1] - radius), radius)
    # Draw bottom rectangle edge
    .lineTo(right_center[0], right_center[1] - radius)
    # Draw right semi-circle
    .radiusArc((right_center[0], right_center[1] + radius), radius)
    .radiusArc((right_center[0], right_center[1] - radius), radius)
    # Draw top rectangle edge back to start
    .close()
    # Extrude to thickness
    .extrude(thickness)
)

# Add first hole at left end
result = result.faces('>Z').workplane(centerOption="CenterOfMass").pushPoints([
    (left_center[0], left_center[1]),
    (right_center[0], right_center[1])
]).hole(hole_diameter)

# Export
result.val().exportStl("Const.stl")