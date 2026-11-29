import cadquery as cq
import math

# Octagon parameters
num_sides = 8
side_length = 1.00328
extrude_height = 0.271665

# Calculate the radius of the circumcircle (R) for a regular octagon
theta = math.pi / num_sides
radius = side_length / (2 * math.sin(math.pi / num_sides))

# Create the 2D octagon on the XY-plane
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
    .extrude(extrude_height)
    # Rotate 22.4 deg about Z, then -90 deg about X
    .rotate((0,0,0), (0,0,1), 22.4)
    .rotate((0,0,0), (1,0,0), -90)
    # Translate to (-0.176576, 0, 0.286546)
    .translate((-0.176576, 0, 0.286546))
)

# Save to STL
result.val().exportStl("ToT.stl")