import cadquery as cq

# Step 1: Define parameters
num_sides = 6
side_length = 1.5
extrude_height = 0.016238

# Calculate the radius of the circumscribed circle for the hexagon
# For a regular polygon: radius = side_length / (2 * sin(pi / n))
import math
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Step 2: Create the hexagonal base and extrude
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)  # CQ polygon expects diameter, so 2*radius
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("Const.stl")