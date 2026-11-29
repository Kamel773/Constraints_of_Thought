import cadquery as cq
import math

# Constants
t_side = 0.929516  # Triangle side length
extrude_height = 0.3
semicircle_diameter = (2/3) * t_side  # ~0.619677
semicircle_radius = semicircle_diameter / 2

# Calculate triangle height
triangle_height = (math.sqrt(3)/2) * t_side

# Triangle vertices (pointing down)
# Base centered at origin, tip pointing downward along -Y
v1 = (-t_side/2, 0)
v2 = (t_side/2, 0)
v3 = (0, -triangle_height)

# Semicircle center is at the bottom tip (v3)
semicircle_center = v3

# Make combined profile (triangle with semicircle cut out)
triangle_with_semicircle = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3])
    .close()
    .moveTo(
        semicircle_center[0] - semicircle_radius,
        semicircle_center[1]
    )
    .threePointArc(
        (semicircle_center[0], semicircle_center[1] + semicircle_radius),
        (semicircle_center[0] + semicircle_radius, semicircle_center[1])
    )
    .close()
)

# Now extrude the 2D profile
result = triangle_with_semicircle.extrude(extrude_height)

# Export
result.val().exportStl("CoT_RS.stl")
