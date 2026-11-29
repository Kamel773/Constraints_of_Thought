import cadquery as cq
import math

base = 1.19143
height = 0.85714
corner_inner_radius = 0.094286
corner_outer_diameter = 0.214604
corner_outer_radius = corner_outer_diameter / 2
extrude_height = 0.085714
hole_diameter = 0.094286

def triangle_points(base, height, cut_height):
    p1 = (-base/2, 0)
    p2 = (base/2, 0)
    p_top = (0, height)
    if cut_height >= height:
        return [p1, p2, p_top, p_top]
    x_left = p1[0] + (p_top[0] - p1[0]) * (cut_height - p1[1]) / (p_top[1] - p1[1])
    x_right = p2[0] + (p_top[0] - p2[0]) * (cut_height - p2[1]) / (p_top[1] - p2[1])
    p3 = (x_right, cut_height)
    p4 = (x_left, cut_height)
    return [p1, p2, p3, p4]

cut_height = height
pts = triangle_points(base, height, cut_height)

wp = cq.Workplane("XY")

vec_base = (pts[1][0] - pts[0][0], pts[1][1] - pts[0][1])
base_len = math.hypot(*vec_base)
ux, uy = vec_base[0]/base_len, vec_base[1]/base_len

bl_center = (pts[0][0] + corner_inner_radius * uy, pts[0][1] - corner_inner_radius * ux)
br_center = (pts[1][0] - corner_inner_radius * uy, pts[1][1] + corner_inner_radius * ux)

bl_start = (pts[0][0] + corner_inner_radius * ux, pts[0][1] + corner_inner_radius * uy)
bl_end = (pts[0][0] + corner_inner_radius * uy, pts[0][1] - corner_inner_radius * ux)
br_start = (pts[1][0] - corner_inner_radius * ux, pts[1][1] - corner_inner_radius * uy)
br_end = (pts[1][0] - corner_inner_radius * uy, pts[1][1] + corner_inner_radius * ux)

p_top_left = pts[3]
p_top_right = pts[2]

sk_points = [bl_end, bl_start, br_start, br_end, p_top_right, p_top_left]
deduped_points = [sk_points[0]]
for pt in sk_points[1:]:
    if pt != deduped_points[-1]:
        deduped_points.append(pt)
# Ensure there are enough points for the next steps, skip the conditional segment if not.
sk = wp.moveTo(*deduped_points[0])
sk = sk.radiusArc(deduped_points[1], corner_inner_radius)
sk = sk.lineTo(*deduped_points[2])
sk = sk.radiusArc(deduped_points[3], corner_inner_radius)
sk = sk.lineTo(*deduped_points[4])
if len(deduped_points) > 5 and deduped_points[4] != deduped_points[5]:
    sk = sk.lineTo(*deduped_points[5])
sk = sk.close()

tri = sk.extrude(extrude_height)

tri = tri.edges(
    cq.NearestToPointSelector((bl_end[0], bl_end[1], 0)) |
    cq.NearestToPointSelector((br_end[0], br_end[1], 0))
).fillet(corner_outer_radius)

hole_centers = [
    ((bl_end[0] + bl_start[0])/2, (bl_end[1] + bl_start[1])/2),
    ((br_end[0] + br_start[0])/2, (br_end[1] + br_start[1])/2),
    ((p_top_left[0]+p_top_right[0])/2, p_top_left[1])
]
for pt in hole_centers:
    tri = tri.faces("<Z").workplane(offset=0).pushPoints([pt]).hole(hole_diameter)

rect_width = 0.25 * base
rect_height = 0.13 * height
rect_center_x = (p_top_left[0] + p_top_right[0])/2
rect_center_y = p_top_left[1] + rect_height/2

bb = tri.val().BoundingBox()
center_y = 0.5*(bb.ymin+bb.ymax)
trans_y = rect_center_y - center_y
trans_x = rect_center_x
tri = tri.faces(">Z").workplane(centerOption="CenterOfBoundBox").transformed(offset=(trans_x, trans_y, 0)).rect(rect_width, rect_height).cutBlind(-extrude_height)

base_center = (0, 0)
base_hole_offset_y = 0.12 * height
tri = tri.faces("<Z").workplane(offset=0).pushPoints([(base_center[0], base_center[1] + base_hole_offset_y)]).hole(0.13 * base)

tri.val().exportStl("MCTS_with_CoT.stl")