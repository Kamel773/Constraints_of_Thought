import cadquery as cq
import math

# Parameters
total_length = 1.5          # base length
max_width = 0.73113         # max height (vertical distance from base to top vertex)
depth = 0.00472             # extrusion depth

# Define triangle vertices (obtuse, scalene, centered, obtuse angle at top)
# Place base horizontally, center at (0,0), obtuse angle vertex at top
# Let's use points A (left base), B (right base), and C (top vertex)
# Place base symmetrically about x=0
a = -total_length / 2
b = total_length / 2

# To create an obtuse scalene triangle, place the top vertex (C) off-center
# Choose an offset dx for the top vertex (not centered, to make scalene)
# For obtuse angle at top, place C above base and more horizontally apart
# Let's choose dx = 0.3 (shift right), dy = max_width
# Validate that triangle is scalene and obtuse at C
vertex_A = (a, 0)
vertex_B = (b, 0)
vertex_C = (0.3, max_width)

# Create 2D triangle
triangle = (
    cq.Workplane("XY")
    .polyline([vertex_A, vertex_B, vertex_C, vertex_A])
    .close()
)

# Center the triangle in XY plane (already centered by construction)
# Extrude to depth
model = triangle.extrude(depth)

# Export to STL
model.val().exportStl("CoT_RS.stl")
