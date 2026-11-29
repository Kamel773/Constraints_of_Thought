import cadquery as cq
import math

# Octagon parameters
side_length = 1.00328
num_sides = 8
height = 0.271665

# Calculate the radius of the circumscribed circle (R) for a regular polygon
# R = s / (2 * sin(pi / n))
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create a regular octagon inscribed in a circle of calculated radius
octagon = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
    .extrude(height)
    .rotate((0, 0, 0), (0, 0, 1), 22.4)
    .rotate((0, 0, 0), (1, 0, 0), -90)
    .translate((-0.176576, 0, 0.286546))
)

# Export as STL
octagon.val().exportStl("CoT_RS.stl")