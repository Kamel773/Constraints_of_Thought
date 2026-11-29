import cadquery as cq

# Define key dimensions
length = 0.725228
height = 0.103604
side_offset = length/4 + 0.0155

# Compute all 7 vertices
pts = [
    (0, 0),
    (length, 0),
    (0.932436, side_offset),
    (1.05676, length/2),
    (0.932436, length - side_offset),
    (length, length),
    (0, length)
]

# Make the pentagon-like wire
wire = cq.Workplane("XY").polyline(pts).close()

# Extrude to given height
solid = wire.extrude(height)

# Translate to center the shape at the origin (optional, for better orientation)
x_center = length/2
# Place the base at Z=0, rotate so the 'bottom' is along X (if desired)
result = solid.translate((-x_center, -length/2, 0)).rotate((0,0,0), (1,0,0), 0)

# Export as STL
result.val().exportStl("ToT.stl")