import cadquery as cq
import math

# Parameters
side_length = 0.929516
extrude_height = 0.3
semicircle_diameter = (2/3) * side_length  # 0.619677
semicircle_radius = semicircle_diameter / 2

# Calculate triangle height
triangle_height = (math.sqrt(3)/2) * side_length

# Vertices of the equilateral triangle (apex pointing downward)
# Place apex at (0, -triangle_height/3), base parallel to X axis
y_apex = -triangle_height/3
# The centroid of equilateral triangle is at 1/3 height from base to apex, so base_y = y_apex + triangle_height
base_y = y_apex + triangle_height
half_base = side_length/2
v1 = (-half_base, base_y)  # Left base
v2 = (half_base, base_y)   # Right base
v3 = (0, y_apex)           # Apex (bottom)

# Create the triangle wire
triangle_wire = cq.Workplane("XY").polyline([v1, v2, v3, v1]).close()
# Convert the wire to a face
triangle_face = triangle_wire.close().toPending().faces().val()

# Semicircle at apex (v3), flat edge parallel to X axis
semicircle_profile = (
    cq.Workplane("XY")
    .center(0, y_apex)
    .moveTo(-semicircle_radius, 0)
    .threePointArc((0, semicircle_radius), (semicircle_radius, 0))
    .lineTo(-semicircle_radius, 0)
    .close()
)
semicircle_face = semicircle_profile.close().toPending().faces().val()

# Combine triangle and subtract semicircle
profile = cq.Workplane("XY").newObject([triangle_face])
profile = profile.cut(cq.Workplane("XY").newObject([semicircle_face]))

# Extrude
result = profile.extrude(extrude_height)

# Export to STL
result.val().exportStl("Const.stl")