import cadquery as cq
import math

# Triangle parameters
side = 0.929516
extrude_height = 0.3
semicircle_diameter = 2/3 * side  # ~0.619677
semicircle_radius = semicircle_diameter / 2

# Calculate height of equilateral triangle
triangle_height = math.sqrt(side**2 - (side/2)**2)

# Define triangle vertices, pointing downwards
v1 = (0, 0)  # bottom vertex
v2 = (-side/2, triangle_height)
v3 = (side/2, triangle_height)

# Create main triangle prism
main = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v1])
    .close()
    .extrude(extrude_height)
)

# Make semicircle as a solid to cut
semicircle = (
    cq.Workplane("XY")
    .center(v1[0], v1[1] - semicircle_radius)
    .circle(semicircle_radius)
    .extrude(extrude_height)
    .translate((0, semicircle_radius, 0))  # Move up to align with v1
)

# Intersect with half-space below the bottom corner to get semicircle (bottom half only)
bbox = main.val().BoundingBox()
cut_box = (
    cq.Workplane("XY")
    .center(0, v1[1] - semicircle_radius)
    .rect(semicircle_diameter * 2, semicircle_radius * 2)
    .extrude(extrude_height)
)
semicircle = semicircle.intersect(cut_box)

# Cut semicircle out of the triangle prism
result = main.cut(semicircle)

# Export as STL
result.val().exportStl("CoT_RS.stl")
