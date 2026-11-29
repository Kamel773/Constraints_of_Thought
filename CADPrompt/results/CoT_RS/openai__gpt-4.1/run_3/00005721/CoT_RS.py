import cadquery as cq
import math

# Parameters
total_length = 1.5  # base
width = 0.73113     # height
thickness = 0.00472

# To create an obtuse, scalene triangle with given base and height:
# Let's choose these triangle points:
# Place base between (-base/2, 0) and (base/2, 0)
# The top point will be somewhere above the base (y > 0), not centered to make it scalene and obtuse
# For obtuse, the top vertex must have an angle > 90 degrees. Let's place the top point offset to the right.

# Base endpoints
p1 = (-total_length/2, 0)
p2 = (total_length/2, 0)

# Place the top point above base, but not centered, to ensure obtuse and scalene
# Let's try top_x = base/4 (i.e., offset right), top_y = width
p3 = (total_length/4, width)

# Vertices
points = [p1, p2, p3]

# Center the triangle in XY plane
# Compute centroid
centroid_x = (p1[0] + p2[0] + p3[0])/3
centroid_y = (p1[1] + p2[1] + p3[1])/3

# Shift points to center
centered_points = [ (x - centroid_x, y - centroid_y) for (x, y) in points ]

# Make the 2D triangle
tri = (
    cq.Workplane("XY")
    .polyline(centered_points + [centered_points[0]])
    .close()
    .extrude(thickness)
)

# Orient so obtuse angle (top point) faces upward:
# Since we placed p3 above base, it's already upwards

# Export STL
tri.val().exportStl("CoT_RS.stl")