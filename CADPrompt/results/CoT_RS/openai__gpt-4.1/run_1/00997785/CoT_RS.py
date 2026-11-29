import cadquery as cq
import math

# Step 1: Draw a regular hexagon with side length 1.50001 units
side_len = 1.50001
hex_radius = side_len / (2 * math.sin(math.pi/6))  # Circumradius from side length
hex_height = 0.409382

hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_radius)
    .extrude(hex_height)
)

# Step 2: Draw a smaller square, side 0.867904 units, centered and rotated 45 degrees
square_side = 0.867904
square_height = 0.272921

square = (
    cq.Workplane("XY")
    .workplane(offset=hex_height)
    .rect(square_side, square_side)
    .rotate((0,0,0), (0,0,1), 45)
    .extrude(square_height)
)

# Step 3: Combine both tiers
result = hexagon.union(square)

# Export
result.val().exportStl("CoT_RS.stl")