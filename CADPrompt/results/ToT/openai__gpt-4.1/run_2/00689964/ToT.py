import cadquery as cq
import math

# Parameters
hex_side = 0.61859
hex_height = 0.214286
bolt_diam = 0.321427
bolt_height = 0.75025

# Calculate hexagon radius (distance from center to vertex)
hex_radius = hex_side / (2 * math.sin(math.pi/6))

# Create the hexagonal head
result = (
    cq.Workplane("XY")
    .polygon(6, 2*hex_radius)
    .extrude(hex_height)
)

# Create the bolt (shaft) as a cylinder
bolt = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(bolt_diam / 2)
    .extrude(bolt_height)
)

# Combine the head and bolt
result = result.union(bolt)

# Export as STL
result.val().exportStl("ToT.stl")