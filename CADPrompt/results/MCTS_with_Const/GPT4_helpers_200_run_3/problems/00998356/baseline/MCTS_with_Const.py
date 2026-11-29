import cadquery as cq
import math

base = 1.19143
height = 0.85714
fillet_r = 0.094286
fillet_outer_d = 0.214604
hole_d = 0.094286
extrude_h = 0.085714

p1 = (-base / 2, 0)
p2 = (base / 2, 0)
p3 = (0, height)

flat_cut_y = height - 0.05

sk = (
    cq.Workplane("XY")
    .moveTo(*p1).lineTo(*p2).lineTo(*p3).close()
)

sk_extruded = sk.extrude(0.01)

verts = sk_extruded.vertices("<Z").vals()
verts_to_fillet = [v for v in verts if abs(v.toTuple()[1]) < 1e-6]
sk_filleted = sk_extruded.fillet(fillet_r, verts_to_fillet)

flat_rect = (
    cq.Workplane("XY")
    .rect(base*2, 0.002)
    .translate((0, flat_cut_y + 0.001))
    .extrude(0.02)
)
sk_flat = sk_filleted.intersect(flat_rect)

sk_final = sk_flat.extrude(extrude_h)

bot_left = (p1[0]+fillet_r, p1[1]+fillet_r)
bot_right = (p2[0]-fillet_r, p2[1]+fillet_r)
top_flat_y = flat_cut_y
flat_width = base * (height - flat_cut_y) / height
top_mid = (0, top_flat_y - 0.001)
holes = [bot_left, bot_right, top_mid]

solid = sk_final
for hx, hy in holes:
    solid = solid.faces("<Z").workplane().center(hx, hy).circle(hole_d/2).cutBlind(-extrude_h-0.001)

solid = solid.edges("<Y and <Z and (%circle").fillet((fillet_outer_d - hole_d)/2)

cut_rect_w = flat_width * 0.6
cut_rect_h = 0.06
solid = solid.cut(
    cq.Workplane("XY")
    .center(0, flat_cut_y - cut_rect_h/2)
    .rect(cut_rect_w, cut_rect_h)
    .extrude(extrude_h + 0.01)
)

base_hole_offset = 0.12
solid = solid.cut(
    cq.Workplane("XY")
    .center(0, base_hole_offset)
    .circle(hole_d/2)
    .extrude(extrude_h + 0.01)
)

result = solid.rotate((0,0,0), (1,0,0), 180).translate((0,0,0))
result.val().exportStl("MCTS_with_Const.stl")
