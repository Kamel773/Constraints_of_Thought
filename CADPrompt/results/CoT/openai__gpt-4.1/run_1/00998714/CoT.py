import cadquery as cq
import math

# Parameters
equilateral_side = 0.929516
semicircle_diameter = (2/3) * equilateral_side  # ~0.619677
semicircle_radius = semicircle_diameter / 2
extrude_height = 0.3

# Calculate the height of the equilateral triangle
triangle_height = (math.sqrt(3)/2) * equilateral_side

# Triangle vertices, pointing downwards
# Place the bottom vertex at (0, 0)
v0 = (0, 0)
v1 = (-equilateral_side/2, triangle_height)
v2 = (equilateral_side/2, triangle_height)

# Create triangle profile
triangle = (
    cq.Workplane("XY")
    .polyline([v0, v1, v2, v0])
    .close()
)

# Extrude the triangle to create a solid
triangle_solid = triangle.extrude(extrude_height)

# Create a semicircular cut profile at bottom vertex
semicircle = (
    cq.Workplane("XY")
    .center(v0[0], v0[1])
    .moveTo(-semicircle_radius, 0)
    .threePointArc((0, -semicircle_radius), (semicircle_radius, 0))
    .close()
    .extrude(extrude_height + 1e-3)  # ensure through cut
)

# Cut the semicircle from the triangle solid
result = triangle_solid.cut(semicircle)

# Save to STL
result.val().exportStl("CoT.stl")
