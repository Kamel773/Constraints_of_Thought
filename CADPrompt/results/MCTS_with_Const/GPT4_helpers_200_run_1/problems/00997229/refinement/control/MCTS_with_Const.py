import cadquery as cq
import math
rect_length = 0.848067
rect_width = 0.197368
end1_diam = 0.157782
end2_diam = 0.196626
hole_diam = 0.094737
thickness = 0.04
center_to_edge = rect_length / 2
end1_center = (-center_to_edge, 0)
end2_center = (center_to_edge, 0)
sk = cq.Workplane("XY")
sk = sk.moveTo(end1_center[0], end1_center[1] - end1_diam/2)
sk = sk.radiusArc((end1_center[0], end1_center[1] + end1_diam/2), end1_diam/2)
sk = sk.lineTo(end1_center[0] + end1_diam/2, rect_width/2)
sk = sk.lineTo(end2_center[0] - end2_diam/2, rect_width/2)
sk = sk.radiusArc((end2_center[0], end2_center[1] + end2_diam/2), end2_diam/2)
sk = sk.radiusArc((end2_center[0], end2_center[1] - end2_diam/2), -end2_diam/2)
sk = sk.lineTo(end2_center[0] - end2_diam/2, -rect_width/2)
sk = sk.lineTo(end1_center[0] + end1_diam/2, -rect_width/2)
sk = sk.close()
solid = sk.extrude(thickness)
result = solid.faces('>Z').workplane(origin=(0,0,thickness), centerOption="ProjectedOrigin") \
    .moveTo(end1_center[0], end1_center[1]).hole(hole_diam, depth=thickness + 0.01) \
    .moveTo(end2_center[0] - end1_center[0], 0).hole(hole_diam, depth=thickness + 0.01)
result.val().exportStl("MCTS_with_Const.stl")
