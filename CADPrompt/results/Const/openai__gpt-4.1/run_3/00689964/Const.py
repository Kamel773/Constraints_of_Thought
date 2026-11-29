import cadquery as cq

# Parameters
hex_side = 0.61859
hex_height = 0.214286
shaft_diameter = 0.321427
shaft_height = 0.75025

# 1. Draw a regular hexagon sketch to form the screw head.
# CadQuery polygon() uses "radius"; we need to convert side length to circumradius.
# For a regular hexagon, circumradius = side / (2 * sin(pi/6)) = side / 1
import math
hex_radius = hex_side / (2 * math.sin(math.pi / 6))  # sin(pi/6) = 0.5, so hex_radius = hex_side / 1 = hex_side
# However, CQ's "polygon" uses radius from center to vertex (circumradius), which is equal to side length for hexagon
# (since sin(pi/6)=0.5, side/(2*0.5)=side)

result = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_radius)  # CQ polygon uses "diameter" as second arg
    .extrude(hex_height)
)

# 2. Draw a concentric circular sketch inside the hexagonal head to represent the screw shaft.
# The circle is placed on the top face of the hex extrude
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(shaft_diameter/2)
    .extrude(shaft_height)
)

# Export the result
result.val().exportStl("Const.stl")