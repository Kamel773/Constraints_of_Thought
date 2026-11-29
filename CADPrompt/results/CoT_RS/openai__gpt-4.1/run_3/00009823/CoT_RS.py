import cadquery as cq

# Parameters
num_sides = 6
side_length = 1.5
extrude_height = 0.016238

# Calculate the circumradius of the hexagon
# For a regular polygon: circumradius = side_length / (2 * sin(pi / n))
import math
circumradius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the hexagonal prism
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * circumradius)
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
