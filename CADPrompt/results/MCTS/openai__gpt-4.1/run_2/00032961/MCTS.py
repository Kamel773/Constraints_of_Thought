import cadquery as cq

# Dimensions
length = 1.49973        # overall length (rectangle + 2 semicircles)
width = 0.16071         # width (rectangle height)
extrude_height = 0.05357
hole_dia = 0.080357

# For ease, compute rectangle length and radius of ends
end_radius = width / 2
rect_length = length - 2 * end_radius

# Start from origin, sketch rectangle with semicircular ends
offset = rect_length / 2

# Create 2D profile: rectangle + two semicircular ends
profile = (
    cq.Workplane("XY")
    .moveTo(-offset, -end_radius)
    .hLine(rect_length)
    .radiusArc((offset, end_radius), end_radius)
    .hLine(-rect_length)
    .radiusArc((-offset, -end_radius), end_radius)
    .close()
)

# Extrude to get solid plate
brace = profile.extrude(extrude_height)

# Hole positions: centers of semicircular ends
hole_offset = rect_length / 2
brace = (
    brace
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(length/2 - end_radius, 0), (-length/2 + end_radius, 0)])
    .hole(hole_dia)
)

# Export as STL
cq.exporters.export(brace, "MCTS.stl")