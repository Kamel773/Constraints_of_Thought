import cadquery as cq
import math

# Parameters
num_sides = 8
side_length = 1.00328
extrude_height = 0.271665
z_angle = 22.4  # degrees
x_angle = -90   # degrees
translate_vec = (-0.176576, 0, 0.286546)

# Calculate the radius of the circumscribed circle for the octagon
# R = s / (2 * sin(pi/n))
radius = side_length / (2 * math.sin(math.pi / num_sides))

# 1. Sketch a regular octagon on the XY plane
octagon = (
    cq.Workplane("XY")
    .polygon(num_sides, 2*radius)  # polygon() takes diameter, so use 2*radius
)

# 2. Extrude to the specified height
solid = octagon.extrude(extrude_height)

# 3. Rotate: first around Z, then X, then translate
solid = (
    solid
    .rotate((0, 0, 0), (0, 0, 1), z_angle)
    .rotate((0, 0, 0), (1, 0, 0), x_angle)
    .translate(translate_vec)
)

# Export to STL
solid.val().exportStl("MCTS.stl")