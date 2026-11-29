import cadquery as cq

# Parameters
length = 1.49973        # overall length
width = 0.16071         # plate width
thickness = 0.05357     # extrusion thickness
hole_dia = 0.080357     # hole diameter
radius = width / 2      # semi-circular end radius

# Base plate with semi-circular ends
y_center = 0
x0 = -length/2 + radius
x1 = length/2 - radius

# Start sketch
plate = (
    cq.Workplane("XY")
    .moveTo(x0, y_center + radius)
    .lineTo(x1, y_center + radius)
    .radiusArc((x1, y_center - radius), -radius)
    .lineTo(x0, y_center - radius)
    .radiusArc((x0, y_center + radius), -radius)
    .close()
    .extrude(thickness)
)

# Hole centers (centered on semi-circular ends)
hole_offset = (length/2) - radius
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

# Cut holes
for (hx, hy) in hole_centers:
    plate = plate.faces('>Z').workplane().pushPoints([(hx, hy)]).hole(hole_dia)

# Export STL
plate.val().exportStl("ToT.stl")