import cadquery as cq
import math

# Parameters
triangle_side = 0.929516
semicircle_diameter = 0.619677
semicircle_radius = semicircle_diameter / 2
extrude_height = 0.3

# Helper: Calculate triangle height
triangle_height = triangle_side * math.sqrt(3) / 2

# Vertices of equilateral triangle, pointing downwards (apex at bottom)
# Place base parallel to X-axis, centered at origin
v1 = (-triangle_side / 2, triangle_height / 3)  # Left base
v2 = (triangle_side / 2, triangle_height / 3)   # Right base
v3 = (0, -2 * triangle_height / 3)              # Bottom apex

# Create the triangle face (corrected: wire().close().toPending().twistExtrude(0) is not necessary)
triangle_wire = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v1])
    .close()
)
triangle_face = triangle_wire.close().faces().val()

# Position the semicircle at the bottom apex
semicircle_center_x = v3[0]
semicircle_center_y = v3[1] + semicircle_radius

semicircle_left = (semicircle_center_x - semicircle_radius, v3[1])
semicircle_right = (semicircle_center_x + semicircle_radius, v3[1])

# Create the semicircular face (as a closed wire, then face)
semicircle = (
    cq.Workplane("XY")
    .moveTo(*semicircle_left)
    .threePointArc((semicircle_center_x, semicircle_center_y), semicircle_right)
    .lineTo(semicircle_right[0], semicircle_right[1])
    .lineTo(semicircle_left[0], semicircle_left[1])
    .close()
)
semicircle_face = semicircle.close().faces().val()

# Now, cut the semicircle from the triangle:
triangle_face_obj = cq.Workplane("XY").add(triangle_face)
semicircle_face_obj = cq.Workplane("XY").add(semicircle_face)
triangle_with_cutout = triangle_face_obj.cut(semicircle_face_obj)

# Extrude the final shape
result = triangle_with_cutout.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS.stl")