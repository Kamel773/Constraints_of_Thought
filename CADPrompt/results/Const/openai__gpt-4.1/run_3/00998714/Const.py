import cadquery as cq
import math

# Parameters
side_length = 0.929516
triangle_height = (math.sqrt(3)/2) * side_length
semicircle_diameter = 0.619677
semicircle_radius = semicircle_diameter / 2
extrude_height = 0.3

# Calculate triangle vertices (pointing downwards, bottom vertex at origin)
# Bottom vertex
v0 = (0, 0)
# The two upper vertices are located symmetrically above the origin
v1 = (-side_length/2, triangle_height)
v2 = (side_length/2, triangle_height)

# Create the triangle as a wire and close it
triangle_wire = (
    cq.Workplane("XY")
    .polyline([v0, v1, v2, v0])
    .close()
    .wire()
    .val()
)

# Make the triangle a face
triangle_face = cq.Face.makeFromWires(triangle_wire)

# Draw semicircle at the bottom vertex (origin), flat face aligned with triangle's base (horizontal, opening upwards)
# The arc from -90 deg to +90 deg, center at (0,0)
start_angle = -90
end_angle = 90
start_point = (
    semicircle_radius * math.cos(math.radians(start_angle)),
    semicircle_radius * math.sin(math.radians(start_angle))
)
end_point = (
    semicircle_radius * math.cos(math.radians(end_angle)),
    semicircle_radius * math.sin(math.radians(end_angle))
)

# Create the semicircle wire
semicircle_wire = (
    cq.Workplane("XY")
    .moveTo(*start_point)
    .threePointArc((0, semicircle_radius), end_point)
    .lineTo(0, 0)  # Close the semicircle to the origin
    .close()
    .wire()
    .val()
)

# Make the semicircle a face
semicircle_face = cq.Face.makeFromWires(semicircle_wire)

# Cut the semicircle from the triangle (both are planar faces)
triangle_with_cutout = triangle_face.cut(semicircle_face)

# Convert the result back to a Workplane for extrusion
triangle_with_cutout_wp = cq.Workplane("XY").add(triangle_with_cutout)

# Extrude the resulting 2D shape
result = triangle_with_cutout_wp.extrude(extrude_height)

# Export to STL
result.val().exportStl("Const.stl")