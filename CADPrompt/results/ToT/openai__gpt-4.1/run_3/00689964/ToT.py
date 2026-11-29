import cadquery as cq
import math

# Parameters
hex_side = 0.61859
hex_height = 0.214286
bolt_diameter = 0.321427
bolt_radius = bolt_diameter / 2
bolt_height = 0.75025

# Draw hexagon head
hexagon = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex_side * math.sin(math.pi/6) / math.sin(math.pi/3))
    .extrude(hex_height)
)

# Draw bolt (cylinder) inside hex head
bolt = (
    cq.Workplane("XY")
    .circle(bolt_radius)
    .extrude(bolt_height)
)

# Combine both parts, aligning the bolt to the bottom of the hex head
screw = hexagon.union(bolt.translate((0, 0, hex_height)))

# Export as STL
screw.val().exportStl("ToT.stl")