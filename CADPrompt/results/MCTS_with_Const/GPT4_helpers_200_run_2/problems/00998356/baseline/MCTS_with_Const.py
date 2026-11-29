import cadquery as cq
import math
base = 1.19143
height = 0.85714
corner_r = 0.094286
corner_d = 0.214604
corner_r_outer = corner_d / 2.0
extrude_h = 0.085714
flat_y = height
p1 = (-base/2, 0)
p2 = (base/2, 0)
p3 = (0, height)
m_left = (p3[1]-p1[1])/(p3[0]-p1[0])
m_right = (p3[1]-p2[1])/(p3[0]-p2[0])
x_flat_left = (flat_y - p1[1])/m_left + p1[0]
x_flat_right = (flat_y - p2[1])/m_right + p2[0]
p4 = (x_flat_left, flat_y)
p5 = (x_flat_right, flat_y)
def distance(pa, pb):
    return math.hypot(pb[0] - pa[0], pb[1] - pa[1])
d1 = distance(p1, p4)
d2 = distance(p2, p5)
# Ensure arc radius is large enough: if not, use a line instead
# CadQuery's radiusArc requires radius >= half chord length.
# We must make sure to avoid near-zero or negative radius
if d1 > 0 and d1/2.0 < corner_r_outer - 1e-7:
    corner_r_outer_adj1 = corner_r_outer
    arc1 = True
elif d1 > 0:
    corner_r_outer_adj1 = d1/2.0 - 1e-7 # just less than half chord
    arc1 = corner_r_outer_adj1 > 0
else:
    corner_r_outer_adj1 = 0
    arc1 = False
if d2 > 0 and d2/2.0 < corner_r_outer - 1e-7:
    corner_r_outer_adj2 = corner_r_outer
    arc2 = True
elif d2 > 0:
    corner_r_outer_adj2 = d2/2.0 - 1e-7
    arc2 = corner_r_outer_adj2 > 0
else:
    corner_r_outer_adj2 = 0
    arc2 = False
wp = cq.Workplane("XY").moveTo(*p1)
if arc1:
    wp = wp.radiusArc(p4, corner_r_outer_adj1)
else:
    wp = wp.lineTo(*p4)
wp = wp.lineTo(*p5)
if arc2:
    wp = wp.radiusArc(p2, corner_r_outer_adj2)
else:
    wp = wp.lineTo(*p2)
wp = wp.lineTo(*p1).close()
def arc_center(p_from, p_to, r):
    x0, y0 = p_from
    x1, y1 = p_to
    mx, my = (x0 + x1)/2, (y0 + y1)/2
    dx, dy = y1 - y0, -(x1 - x0)
    length = math.hypot(dx, dy)
    if length == 0:
        return (mx, my)
    px, py = dx/length, dy/length
    cx, cy = mx + px * r, my + py * r
    return (cx, cy)
angle_base = math.atan2(height, base/2)
hole_offset = 0.13
bl_hole = (p1[0] + (corner_r_outer + hole_offset)*math.cos(angle_base),
           p1[1] + (corner_r_outer + hole_offset)*math.sin(angle_base))
br_hole = (p2[0] - (corner_r_outer + hole_offset)*math.cos(angle_base),
           p2[1] + (corner_r_outer + hole_offset)*math.sin(angle_base))
flat_len = math.hypot(p5[0]-p4[0], p5[1]-p4[1])
top_hole_x = (p4[0] + p5[0])/2
hole_offset_top = 0.12
top_hole = (top_hole_x, flat_y - hole_offset_top)
solid = wp.extrude(extrude_h)
solid = (
    solid
    .faces("<Z").workplane(centerOption="CenterOfMass")
    .pushPoints([bl_hole, br_hole, top_hole])
    .hole(0.094286)
)
rect_cut_w = 0.35
rect_cut_h = 0.14
rect_cut_x = top_hole_x
rect_cut_y = flat_y - rect_cut_h/2
solid = (
    solid
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(rect_cut_x, rect_cut_y)
    .rect(rect_cut_w, rect_cut_h)
    .cutBlind(-extrude_h)
)
base_cyl_x = 0
base_cyl_y = -0.13
solid = (
    solid
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(base_cyl_x, base_cyl_y)
    .hole(0.15)
)
result = solid
result.val().exportStl("MCTS_with_Const.stl")
