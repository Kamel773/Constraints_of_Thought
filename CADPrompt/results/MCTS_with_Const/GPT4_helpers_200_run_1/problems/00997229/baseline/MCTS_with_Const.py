import cadquery as cq
import math
# Parameters
rect_length = 0.848067
rect_width = 0.197368
end1_diam = 0.157782  # Smaller end
end2_diam = 0.196626  # Larger end
hole_diam = 0.094737
thickness = 0.04  # Arbitrary, thin wrench
# Positions
center_to_edge = rect_length / 2
end1_center = (-center_to_edge, 0)
end2_center = (center_to_edge, 0)
# Build 2D profile
sk = cq.Workplane("XY")
# Start at left end circle center
sk = sk.moveTo(*end1_center)
# Draw left (smaller) arc (half circle, bottom)
sk = sk.radiusArc((end1_center[0], -end1_diam/2), -end1_diam/2)
# Line to left-bottom corner of rectangle
sk = sk.lineTo(end1_center[0] + end1_diam/2, -rect_width/2)
# Line along bottom edge to right-bottom corner
sk = sk.lineTo(end2_center[0] - end2_diam/2, -rect_width/2)
# Right arc (larger end, bottom)
sk = sk.radiusArc((end2_center[0], -end2_diam/2), -end2_diam/2)
# Arc up (right end, top)
sk = sk.radiusArc((end2_center[0], end2_diam/2), end2_diam/2)
# Line to right-top corner of rectangle
sk = sk.lineTo(end2_center[0] - end2_diam/2, rect_width/2)
# Line along top edge to left-top corner
sk = sk.lineTo(end1_center[0] + end1_diam/2, rect_width/2)
# Left arc (smaller end, top)
sk = sk.radiusArc((end1_center[0], end1_diam/2), end1_diam/2)
# Close the profile
sk = sk.close()
# Extrude
solid = sk.extrude(thickness)
# Cut holes at both ends (centered)
result = solid.faces('>Z').workplane(centerOption="CenterOfMass") \
    .moveTo(*end1_center).hole(hole_diam, depth=thickness + 0.01) \
    .moveTo(end2_center[0] - end1_center[0], 0).hole(hole_diam, depth=thickness + 0.01)
result.val().exportStl("MCTS_with_Const.stl")