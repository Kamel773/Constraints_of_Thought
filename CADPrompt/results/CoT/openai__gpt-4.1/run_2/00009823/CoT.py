import cadquery as cq

# Parameters
side_length = 1.5
num_sides = 6
height = 0.016238

# Calculate the radius of the circumscribed circle
import math
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the hexagonal prism
hex_prism = (
    cq.Workplane("XY")
    .polygon(num_sides, radius)
    .extrude(height)
)

# Export as STL
hex_prism.val().exportStl("CoT.stl")