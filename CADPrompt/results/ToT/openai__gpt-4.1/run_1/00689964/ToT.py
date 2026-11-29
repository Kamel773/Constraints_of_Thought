import cadquery as cq
import math

# Parameters
hex_side = 0.61859
hex_extrude = 0.214286
bolt_diameter = 0.321427
bolt_radius = bolt_diameter / 2.0
bolt_extrude = 0.75025

# Calculate the radius of the circumscribed circle for the hexagon
hex_radius = hex_side / (2 * math.sin(math.pi / 6))

# Create the hexagonal head
hex_head = (
    cq.Workplane('XY')
    .polygon(6, 2*hex_radius)
    .extrude(hex_extrude)
)

# Create the bolt shaft (circle)
bolt_shaft = (
    cq.Workplane('XY')
    .circle(bolt_radius)
    .extrude(bolt_extrude)
)

# Combine: Place the bolt shaft on top of the hex head
screw = hex_head.union(bolt_shaft.translate((0, 0, hex_extrude)))

# Export to STL
screw.val().exportStl("ToT.stl")