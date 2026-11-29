import cadquery as cq
import math

# Triangle parameters
length = 1.5       # base of triangle
width = 0.73113    # height of triangle
thickness = 0.00472  # extrusion depth

# Define vertices for an obtuse scalene triangle
# We'll place the base horizontally, center at (0,0), and make the top vertex (obtuse angle) upwards
# Let base vertices at (-length/2, 0) and (length/2, 0)
# Choose an obtuse triangle by moving the top vertex off the perpendicular axis

# Place obtuse angle at the top
# Let the third vertex be at (x3, width), where x3 ≠ 0 for scalene
x1, y1 = -length/2, 0
x2, y2 =  length/2, 0
x3_shift = 0.25   # shift off center to ensure scalene & obtuse
x3 = x3_shift
# The width is the y-coordinate

vertices = [
    (x1, y1),
    (x2, y2),
    (x3, width)
]

# Center the triangle around (0,0):
# Compute centroid and shift
centroid_x = (x1 + x2 + x3) / 3
centroid_y = (y1 + y2 + width) / 3
centered_vertices = [ (x-centroid_x, y-centroid_y) for x,y in vertices ]

# Build the triangle and extrude
result = (
    cq.Workplane("XY")
    .polyline(centered_vertices + [centered_vertices[0]])
    .close()
    .extrude(thickness)
)

# Export as STL
result.val().exportStl("ToT.stl")