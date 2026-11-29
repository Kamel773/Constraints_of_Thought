import cadquery as cq
import math
D1 = 0.485133
D2 = 0.157385
extrude_thickness = 0.243343
profile_length = 0.993343
R1 = D1 / 2
R2 = D2 / 2
d_circles = profile_length - (R1 + R2)
center1 = (0, 0)
center2 = (d_circles, 0)
dx = center2[0] - center1[0]
dy = center2[1] - center1[1]
dist = math.hypot(dx, dy)
angle_between_centers = math.atan2(dy, dx)
# External tangent points
angle_offset = math.acos((R1 - R2) / dist)
theta1 = angle_between_centers + angle_offset
theta2 = angle_between_centers + angle_offset
theta3 = angle_between_centers - angle_offset
theta4 = angle_between_centers - angle_offset
# On large circle
p1 = (center1[0] + R1 * math.cos(theta1), center1[1] + R1 * math.sin(theta1))
p4 = (center1[0] + R1 * math.cos(theta3), center1[1] + R1 * math.sin(theta3))
# On small circle
p2 = (center2[0] + R2 * math.cos(theta2), center2[1] + R2 * math.sin(theta2))
p3 = (center2[0] + R2 * math.cos(theta4), center2[1] + R2 * math.sin(theta4))
wp = cq.Workplane('XY')
profile = wp.moveTo(*p1).threePointArc(center1, p4).lineTo(*p3).threePointArc(center2, p2).lineTo(*p1)
result = profile.close().extrude(extrude_thickness)
result.val().exportStl('MCTS_with_Const.stl')
