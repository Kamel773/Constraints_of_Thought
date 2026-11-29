import cadquery as cq

# Parameters
num_sides = 6
side_length = 1.5
extrude_height = 0.016238

# Calculate the circumscribed radius of the hexagon
import math
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the hexagonal prism
hex_prism = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius * math.sin(math.pi / num_sides))
    .extrude(extrude_height)
)

# Export as STL
hex_prism.val().exportStl("ToT.stl")