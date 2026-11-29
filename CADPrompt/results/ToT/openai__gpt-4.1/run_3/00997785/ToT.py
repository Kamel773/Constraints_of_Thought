import cadquery as cq
import math

# Parameters
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921

# Create hexagon base
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_side*math.cos(math.pi/6))  # Circumradius for side length s: s / (2*sin(pi/n)) but cq polygon expects diameter
    .extrude(hex_height)
)

# Create rotated square tier
square = (
    cq.Workplane("XY")
    .rect(square_side, square_side)
    .rotate((0,0,0), (0,0,1), 45)
    .extrude(square_height)
    .translate((0,0,hex_height))
)

# Combine both shapes
result = hexagon.union(square)

# Export as STL
result.val().exportStl("ToT.stl")