import cadquery as cq
import math
rect_length = 0.848067
rect_width = 0.197368
end1_diam = 0.257782
end2_diam = 0.296626
hole_diam = 0.094737
thickness = 0.05
center1_x = - (rect_length / 2)
center2_x =   (rect_length / 2)
r1 = end1_diam / 2
r2 = end2_diam / 2
half_w = rect_width / 2
if half_w > r1 or half_w > r2:
    raise ValueError("Rectangle width cannot be larger than end diameter.")
# Build profile using proper tangent arcs from edges (not points)
sk = (
    cq.Workplane("XY")
    .moveTo(center1_x, half_w)
    .threePointArc((center1_x - r1, 0), (center1_x, -half_w))
    .lineTo(center2_x, -half_w)
    .threePointArc((center2_x + r2, 0), (center2_x, half_w))
    .close()
)
result = sk.extrude(thickness)
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(center1_x, 0), (center2_x, 0)])
    .hole(hole_diam)
)
result.val().exportStl("MCTS_with_Const.stl")