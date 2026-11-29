import cadquery as cq
import math
side = 0.929516
height = math.sqrt(3) / 2 * side
p0 = (0, 0)
p1 = (side, 0)
p2 = (side / 2, -height)
diameter = 0.619677
radius = diameter / 2
corner = p2
triangle = cq.Workplane("XY").polyline([p0, p1, p2, p0]).close()
semicircle_wire = (
    cq.Workplane("XY")
    .moveTo(corner[0] - radius, corner[1])
    .threePointArc((corner[0], corner[1] - radius), (corner[0] + radius, corner[1]))
    .close()
)
triangle_face = triangle.close().consolidateWires().wire()
semicircle = semicircle_wire.close().consolidateWires().wire()
profile = triangle_face.cut(semicircle)
solid = profile.extrude(0.3)
solid.val().exportStl("MCTS_with_CoT.stl")