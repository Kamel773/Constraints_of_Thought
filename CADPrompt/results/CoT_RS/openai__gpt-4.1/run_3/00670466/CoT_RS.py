import cadquery as cq
import math

# Parameters
t_base = 0.150756  # length of the base of the triangle
h = 1.5            # height from base to apex
extrude_height = 0.188445  # extrusion height

# To make an isosceles triangle with base angles close to 90 deg, the triangle is very tall and skinny.
# Place the base horizontally, centered at the origin.

# Base vertices
p1 = (-t_base/2, 0)
p2 = (t_base/2, 0)
# Apex vertex directly above the center of the base
p3 = (0, h)

# Create the triangle and extrude
result = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")