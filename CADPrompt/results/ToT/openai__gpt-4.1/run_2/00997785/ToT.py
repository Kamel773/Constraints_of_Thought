import cadquery as cq
import math

# Parameters
hex_side = 1.50001
hex_height = 0.409382
sq_side = 0.867904
sq_height = 0.272921

# Calculate radius of circumscribed circle for hexagon: r = s
hex_radius = hex_side

# Create hexagon base
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_radius*math.sin(math.pi/6))  # side = 2*r*sin(pi/6)
    .extrude(hex_height)
)

# Create rotated square on top
square = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(sq_side, sq_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .workplane(offset=hex_height)
    .extrude(sq_height)
)

# Combine the two shapes
result = hexagon.union(square)

# Export as STL
result.val().exportStl("ToT.stl")