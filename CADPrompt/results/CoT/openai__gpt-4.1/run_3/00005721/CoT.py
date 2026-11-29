import cadquery as cq
import math

# Parameters
total_length = 1.5  # base length
height = 0.73113    # triangle height
extrude_depth = 0.00472

# Let's construct an obtuse scalene triangle.
# We'll put the base at y = -height/2, and one vertex at the top at y = +height/2.
# Place vertex A at (-total_length/2, -height/2)
# Place vertex B at (total_length/2, -height/2)
# Place vertex C at (x3, height/2), where x3 is offset so that triangle is scalene and obtuse.
# To ensure the triangle is obtuse and scalene, place the top vertex C off-center.

# Let's pick x3 so that the triangle is scalene and the top angle is obtuse.
# For example, place x3 closer to one end, e.g., x3 = base/2 - 0.3*base
x3 = (total_length/2) - 0.3*total_length  # offset from center

# Vertices
A = (-total_length/2, -height/2)
B = (total_length/2, -height/2)
C = (x3, height/2)

# Create the triangle sketch
triangle = (
    cq.Workplane("XY")
    .polyline([A, B, C])
    .close()
    .center(0,0)
    .extrude(extrude_depth, both=True)
)

# Export as STL
triangle.val().exportStl("CoT.stl")