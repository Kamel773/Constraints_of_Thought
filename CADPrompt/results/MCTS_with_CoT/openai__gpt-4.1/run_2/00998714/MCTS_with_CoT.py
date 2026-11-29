import cadquery as cq
import math
side = 0.929516
height = 0.3
semicircle_diameter = 0.619677
semicircle_radius = semicircle_diameter / 2
tri_height = (math.sqrt(3) / 2) * side
v0 = (0, -tri_height / 3)
v1 = (-side / 2, tri_height * 2 / 3)
v2 = (side / 2, tri_height * 2 / 3)
semicircle_center = v0
arc_start = (semicircle_center[0] - semicircle_radius, semicircle_center[1])
arc_end = (semicircle_center[0] + semicircle_radius, semicircle_center[1])
# Build the triangle wire
wp = cq.Workplane("XY")
tri_wire = wp.moveTo(*v0).lineTo(*v1).lineTo(*v2).close()
# Build the semicircular cutout as a wire (arc plus chord)
semicircle = (
    cq.Workplane("XY")
    .moveTo(*arc_start)
    .threePointArc((semicircle_center[0], semicircle_center[1] - semicircle_radius), arc_end)
    .lineTo(*semicircle_center)
    .close()
)
# Union the two wires as a single, compound wire (triangle with semicircle cutout)
triangle_face = tri_wire.faces().val()
semicircle_face = semicircle.faces().val()
# Cut the semicircle from the triangle
final_face = triangle_face.cut(semicircle_face)
# Extrude the resulting face
result = cq.Workplane("XY").add(final_face).extrude(height)
result.val().exportStl("MCTS_with_CoT.stl")