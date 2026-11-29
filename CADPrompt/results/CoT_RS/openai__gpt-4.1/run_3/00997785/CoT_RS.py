import cadquery as cq
import math

# Step 1: Draw a regular hexagon with side length 1.50001 and extrude
hex_side = 1.50001
hex_radius = hex_side / (2 * math.sin(math.pi / 6))  # radius from center to vertex
hex_height = 0.409382

hexagon = (
    cq.Workplane('XY')
    .polygon(6, 2 * hex_radius)  # CadQuery polygon uses circumscribed diameter
    .extrude(hex_height)
)

# Step 2: Draw a smaller square, centered, rotated 45 degrees, and extrude
square_side = 0.867904
square_height = 0.272921

square = (
    cq.Workplane('XY')
    .workplane(offset=hex_height)
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .extrude(square_height)
)

# Step 3: Combine the two solids
result = hexagon.union(square)

# Save as STL
result.val().exportStl("CoT_RS.stl")
