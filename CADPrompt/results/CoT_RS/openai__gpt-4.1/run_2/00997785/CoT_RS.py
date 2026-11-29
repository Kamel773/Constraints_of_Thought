import cadquery as cq
import math

# Step 1: Draw a regular hexagon with side length 1.50001
side_len = 1.50001
hex_radius = side_len / (2 * math.sin(math.pi / 6))  # circumradius for hexagon

hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius)  # polygon takes diameter
    .extrude(0.409382)
)

# Step 2: Draw a smaller square, centered, rotated by 45 degrees
square_side = 0.867904
square = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .extrude(0.272921)
    .translate((0, 0, 0.409382))
)

# Step 3: Combine hexagon and square
tiered_object = hexagon.union(square)

tiered_object.val().exportStl("CoT_RS.stl")