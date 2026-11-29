import cadquery as cq

# Hexagon parameters
side_length = 1.5
num_sides = 6
height = 0.016238

# Calculate the circumscribed circle radius (distance from center to vertex)
import math
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create hexagonal prism
hex_prism = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
    .extrude(height)
)

# Export as STL
hex_prism.val().exportStl("ToT.stl")