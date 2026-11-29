import cadquery as cq
import math

# Parameters
octagon_side = 1.00328
extrude_height = 0.271665
rotate_z_deg = 22.4
rotate_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

# Calculate the circumradius (R) of a regular octagon given the side length (a)
# R = a / (2 * sin(pi / 8))
circumradius = octagon_side / (2 * math.sin(math.pi / 8))

# Create a regular octagon polygon centered at the origin
result = (
    cq.Workplane("XY")
    .polygon(8, 2 * circumradius)
    .extrude(extrude_height)
    .rotate((0, 0, 0), (0, 0, 1), rotate_z_deg)
    .rotate((0, 0, 0), (1, 0, 0), rotate_x_deg)
    .translate(translate_vec)
)

# Export as STL
result.val().exportStl("CoT.stl")
