import cadquery as cq
import math

# Parameters
gon_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921

# Calculate the distance from center to a flat of the hexagon (apothem)
hex_radius = gon_side / (2 * math.sin(math.pi / 6))

# Create the hexagon base
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius)
    .extrude(hex_height)
)

# Centered and rotated square on top of hexagon
square = (
    cq.Workplane("XY")
    .workplane(offset=hex_height)
    .rect(square_side, square_side)
    .rotate((0,0,0), (0,0,1), 45)
    .extrude(square_height)
)

# Combine the two solids
result = hexagon.union(square)

# Export to STL
result.val().exportStl("CoT.stl")