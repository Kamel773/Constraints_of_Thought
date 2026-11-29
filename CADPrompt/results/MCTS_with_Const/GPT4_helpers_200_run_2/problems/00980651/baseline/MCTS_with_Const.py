import cadquery as cq
import math
# Hexagon parameters
hex_side = 1.47802
hex_sides = 6
hex_height = 0.5
# Calculate hexagon radius (distance from center to vertex)
hex_radius = hex_side / (2 * math.sin(math.pi / hex_sides))
# Create hexagon and extrude
hexagon = (
    cq.Workplane("XY")
    .polygon(hex_sides, 2 * hex_radius)
    .extrude(hex_height)
)
# Cylinder parameters
dia_cyl = 1.2
ht_cyl = 0.25
# Place cylinder on top of hexagon (concentric) and union
result = (
    hexagon.union(
        cq.Workplane("XY")
        .circle(dia_cyl / 2)
        .extrude(ht_cyl)
        .translate((0, 0, hex_height))
    )
)
result.val().exportStl("MCTS_with_Const.stl")