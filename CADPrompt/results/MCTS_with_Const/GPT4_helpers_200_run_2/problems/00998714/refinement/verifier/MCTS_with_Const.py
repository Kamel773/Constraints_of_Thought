import cadquery as cq
from math import sqrt
side = 0.929516
triangle_height = sqrt(3) / 2 * side
cutout_diam = 0.619677
cutout_radius = cutout_diam / 2
extrude_height = 0.3
p0 = (0, 0)
p1 = (-side / 2, triangle_height)
p2 = (side / 2, triangle_height)
# Create triangle and extrude to solid
triangle = cq.Workplane("XY").polyline([p0, p1, p2]).close().extrude(extrude_height)
# Create semicircular cutout as a face, then extrude through height
semicircle_wire = cq.Workplane("XY").moveTo(-cutout_radius, 0).threePointArc((0, cutout_radius), (cutout_radius, 0)).lineTo(0, 0).close()
semicircle_solid = semicircle_wire.extrude(extrude_height + 1e-3)
result = triangle.cut(semicircle_solid)
result.val().exportStl("MCTS_with_Const.stl")