import cadquery as cq
import math

base = 1.19143
height = 0.85714
corner_radius = 0.094286
corner_outer_diam = 0.214604
corner_outer_radius = corner_outer_diam / 2
hole_diam = 0.094286
thickness = 0.085714
flat_y = height

half_base = base / 2
v0 = (-half_base, 0)
v1 = (half_base, 0)
v2 = (0, height)

triangle_wire = cq.Workplane("XY").polyline([v0, v1, v2, v0])
triangle_face = triangle_wire.close().faces().val()

c0_outer = cq.Workplane("XY").moveTo(*v0).circle(corner_outer_radius).extrude(0.01)
c1_outer = cq.Workplane("XY").moveTo(*v1).circle(corner_outer_radius).extrude(0.01)
tri_extruded = cq.Workplane("XY").add(triangle_face).extrude(0.01)
union = tri_extruded.union(c0_outer).union(c1_outer)
face2d = union.faces("<Z").val()

flat_rect = cq.Workplane("XY").moveTo(0, flat_y + 0.05).rect(base * 2, 0.1).extrude(0.01)
face2d_wp = cq.Workplane("XY").add(face2d)
face2d_cut = face2d_wp.cut(flat_rect)
face2d = face2d_cut.faces().val()

solid = cq.Workplane("XY").add(face2d).extrude(thickness)

verts = solid.vertices("<Y")
bottom_pts = sorted(verts.vals(), key=lambda v: v.toTuple()[1])[:2]
solid = solid.edges().fillet(corner_radius, bottom_pts)

hole_offset = 0.16
hole_depth = thickness + 0.01
hole_positions = [
    (v0[0] + (v2[0] - v0[0]) * hole_offset, v0[1] + (v2[1] - v0[1]) * hole_offset),
    (v1[0] + (v2[0] - v1[0]) * hole_offset, v1[1] + (v2[1] - v1[1]) * hole_offset),
    (0, flat_y - 0.04)
]
for (hx, hy) in hole_positions:
    solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(hx, hy)]).hole(hole_diam, hole_depth)

rect_width = 0.32
rect_height = 0.12
rect_y = flat_y - rect_height / 2
solid = solid.faces(">Z").workplane(centerOption="CenterOfMass").center(0, rect_y - height / 2).rect(rect_width, rect_height).cutBlind(-thickness * 1.1)

dist_from_base = 0.15
solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").center(0, dist_from_base).hole(0.13, thickness + 0.01)

final = solid.rotate((0, 0, 0), (1, 0, 0), 0)
final = final.translate((0, 0, 0))

final.val().exportStl("MCTS_with_CoT.stl")