import cadquery as cq

# Parameters
total_length = 1.49973
rect_width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
radius = rect_width / 2

# Start a workplane
result = (
    cq.Workplane("XY")
    # Draw the left semi-circle
    .moveTo(-total_length/2 + radius, 0)
    .radiusArc(( -total_length/2 + radius, radius), -radius)
    # Draw the top edge
    .lineTo( total_length/2 - radius, radius)
    # Draw the right semi-circle
    .radiusArc((total_length/2 - radius, 0), -radius)
    # Draw the bottom edge
    .lineTo( -total_length/2 + radius, -radius)
    .close()
    # Extrude
    .extrude(thickness)
)

# Hole positions (centered on each semi-circular end)
hole_offset = (total_length/2) - radius
result = (
    result
    .faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(-hole_offset, 0), (hole_offset, 0)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")