import cadquery as cq

# Parameters
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
radius = width / 2

# Build the main rectangular part
plate = (
    cq.Workplane("XY")
    .rect(length - width, width)
    .extrude(thickness)
)

# Add semicircular ends by fusing cylinders at both sides
plate = (
    plate
    .union(
        cq.Workplane("XY")
        .center((length/2)-(radius), 0)
        .circle(radius)
        .extrude(thickness)
    )
    .union(
        cq.Workplane("XY")
        .center(-((length/2)-(radius)), 0)
        .circle(radius)
        .extrude(thickness)
    )
)

# Cut the holes at the semicircular ends
hole_offset = (length / 2) - radius
hole_positions = [(-hole_offset, 0), (hole_offset, 0)]
plate = plate.faces('>Z').workplane().pushPoints(hole_positions).hole(hole_dia)

# Export as STL
plate.val().exportStl("CoT_RS.stl")
