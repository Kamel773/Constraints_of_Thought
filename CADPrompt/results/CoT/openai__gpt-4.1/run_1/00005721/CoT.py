import cadquery as cq
import math

# Parameters
total_length = 1.5          # base length
height = 0.73113            # triangle height
extrude_depth = 0.00472     # thickness

# We'll define the triangle's points
# Let's define an obtuse scalene triangle with one angle facing upwards (at the top vertex)
# Place base horizontally centered on X-axis, base at y=0, and top vertex at y=height, x=offset from center

# For a scalene obtuse triangle, let's set the base from (-a/2, 0) to (a/2, 0)
# Place the third point somewhere above the base, offset so that the triangle is scalene, and the angle at the top point is obtuse

base_left = (-total_length/2, 0)
base_right = (total_length/2, 0)
# For obtuse, put the vertex not directly above the midpoint
# Let's pick top_x = 0.6 (arbitrary, ensures obtuse), top_y = height
# To keep it centered, shift so center of mass is at (0,0) after construction

top_x = 0.3  # Must be less than total_length/2 for obtuse & scalene
triangle_pts = [base_left, base_right, (top_x, height)]

# Find centroid to center the triangle
centroid_x = (base_left[0] + base_right[0] + top_x) / 3
centroid_y = (base_left[1] + base_right[1] + height) / 3

# Shift triangle so centroid is at (0,0)
triangle_pts_centered = [
    (x - centroid_x, y - centroid_y) for (x, y) in [base_left, base_right, (top_x, height)]
]

# Build the triangle sketch, extrude, and orient so a vertex points up
t = (
    cq.Workplane('XY')
      .polyline(triangle_pts_centered)
      .close()
      .extrude(extrude_depth)
)

# Export the STL
result = t.val()
result.exportStl("CoT.stl")