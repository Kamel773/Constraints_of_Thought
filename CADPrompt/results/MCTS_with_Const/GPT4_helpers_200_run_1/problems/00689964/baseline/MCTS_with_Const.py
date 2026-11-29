import cadquery as cq
import math

# Parameters
hex_side = 0.61859
hex_extrude = 0.214286
shaft_diam = 0.321427
shaft_extrude = 0.75025

# Calculate the radius of the circumscribed circle of the hexagon
hex_radius = hex_side / (2 * math.sin(math.pi / 6))  # sin(30 deg) = 0.5

# Draw the hexagonal head
result = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_radius)
    .extrude(hex_extrude)
)

# Draw the shaft (cylinder) on top of the hex head
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(shaft_diam / 2)
    .extrude(shaft_extrude)
)

result.val().exportStl("MCTS_with_Const.stl")