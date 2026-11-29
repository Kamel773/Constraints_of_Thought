import cadquery as cq
import math

horiz_len = 0.024896
vert_curved_len = 0.752339
extrude_depth = 0.018672
section_width = 0.015
curve_radius = 0.12
spline_arc_angle = vert_curved_len / curve_radius
arc_center_x = horiz_len - curve_radius
arc_center_y = 0
start_angle = 0
end_angle = spline_arc_angle
arc_end_x = arc_center_x + curve_radius * math.cos(end_angle)
arc_end_y = arc_center_y + curve_radius * math.sin(end_angle)
straight_len = 0.08
straight_end_x = arc_end_x
straight_end_y = arc_end_y + straight_len
outer_pts = []
outer_pts.append((0, 0))
outer_pts.append((horiz_len, 0))
arc_pts = []
num_arc_pts = 8
for i in range(1, num_arc_pts+1):
    ang = start_angle + (end_angle - start_angle) * i / num_arc_pts
    x = arc_center_x + curve_radius * math.cos(ang)
    y = arc_center_y + curve_radius * math.sin(ang)
    arc_pts.append((x, y))
outer_pts.extend(arc_pts)
outer_pts.append((straight_end_x, straight_end_y))
inner_arc_radius = curve_radius - section_width
inner_arc_center_x = horiz_len - inner_arc_radius
inner_arc_center_y = 0
inner_arc_pts = []
for i in reversed(range(num_arc_pts+1)):
    ang = start_angle + (end_angle - start_angle) * i / num_arc_pts
    x = inner_arc_center_x + inner_arc_radius * math.cos(ang)
    y = inner_arc_center_y + inner_arc_radius * math.sin(ang)
    inner_arc_pts.append((x, y))
inner_top_x = straight_end_x - section_width
inner_top_y = straight_end_y
inner_horiz_x = 0
inner_horiz_y = section_width
profile = cq.Workplane("XY").moveTo(*outer_pts[0])
profile = profile.lineTo(*outer_pts[1])
for pt in arc_pts:
    profile = profile.lineTo(*pt)
profile = profile.lineTo(*outer_pts[-1])
profile = profile.lineTo(inner_top_x, inner_top_y)
for pt in inner_arc_pts:
    profile = profile.lineTo(*pt)
profile = profile.lineTo(inner_horiz_x, inner_horiz_y)
profile = profile.close()
result = profile.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
