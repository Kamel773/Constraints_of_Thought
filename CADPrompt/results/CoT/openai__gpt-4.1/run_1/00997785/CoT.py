import cadquery as cq
import math

# Parameters
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921

# Calculate hexagon radius (distance from center to vertex)
hex_radius = hex_side / (2 * math.sin(math.pi / 6))

# Create the base hexagon
result = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius)
    .extrude(hex_height)
)

# Create the rotated square on top
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .extrude(square_height)
)

# Export as STL
result.val().exportStl("CoT.stl")