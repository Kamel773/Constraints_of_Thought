import cadquery as cq

# Parameters
num_sides = 6
side_length = 1.5
height = 0.016238

# Calculate the circumradius of the hexagon
import math
circumradius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the 2D hexagon
hexagon = cq.Workplane("XY").polygon(num_sides, 2 * circumradius)

# Extrude to create the prism
hex_prism = hexagon.extrude(height)

# Export to STL
hex_prism.val().exportStl("CoT.stl")