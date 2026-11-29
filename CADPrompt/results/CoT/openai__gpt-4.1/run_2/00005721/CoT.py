import cadquery as cq
import math

# Parameters
total_length = 1.5  # base length
width = 0.73113     # triangle height
extrude_depth = 0.00472

# We will manually specify vertices for an obtuse, scalene triangle
# Vertex A (bottom left)
x0, y0 = -total_length/2, -width/2
# Vertex B (bottom right)
x1, y1 = total_length/2, -width/2
# Vertex C (top, obtuse angle)
# Place C so that the triangle is scalene and obtuse. We'll set it above the base, but not at the midpoint.
# Let's pick a point shifted left from the base midpoint
offset = 0.3  # shift left to make the triangle scalene and obtuse
x2 = -offset
# y2 should be above the base
y2 = width/2

# Vertices in correct order (counter-clockwise)
vertices = [
    (x0, y0),  # A
    (x1, y1),  # B
    (x2, y2)   # C (obtuse, not at midpoint)
]

# Create the triangle wire
triangle = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
    .extrude(extrude_depth)
)

# Save as STL
triangle.val().exportStl("CoT.stl")
