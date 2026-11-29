import cadquery as cq
import math
D1 = 0.485133
D2 = 0.157385
extrude_thickness = 0.243343
profile_length = 0.993343
R1 = D1 / 2
R2 = D2 / 2
center_dist = profile_length - (R1 + R2)
center1 = (0, 0)
center2 = (center_dist, 0)
d = center_dist
cos_val = (R1 - R2) / d
cos_val = min(1, max(-1, cos_val))
angle_offset = math.acos(cos_val)
p1 = (center1[0] + R1 * math.sin(angle_offset), center1[1] + R1 * math.cos(angle_offset))
p2 = (center2[0] + R2 * math.sin(angle_offset), center2[1] + R2 * math.cos(angle_offset))
p4 = (center1[0] - R1 * math.sin(angle_offset), center1[1] - R1 * math.cos(angle_offset))
p3 = (center2[0] - R2 * math.sin(angle_offset), center2[1] - R2 * math.cos(angle_offset))
wp = cq.Workplane("XY")
profile = (
    wp.moveTo(*p1)
      .threePointArc(((p1[0]+p4[0])/2, (p1[1]+p4[1])/2), p4)
      .lineTo(*p3)
      .threePointArc(((p3[0]+p2[0])/2, (p3[1]+p2[1])/2), p2)
      .lineTo(*p1)
      .close()
)
result = profile.extrude(extrude_thickness)
result.val().exportStl("MCTS_with_Const.stl")