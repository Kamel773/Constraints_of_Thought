import cadquery as cq

# Number of sides
num_sides = 6
# Side length
side_length = 1.5
# Extrusion height
height = 0.016238

# Calculate the radius of the circumscribed circle
import math
radius = side_length / (2 * math.sin(math.pi / num_sides))

result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius * math.sin(math.pi / num_sides))
    .extrude(height)
)

result.val().exportStl("ToT.stl")