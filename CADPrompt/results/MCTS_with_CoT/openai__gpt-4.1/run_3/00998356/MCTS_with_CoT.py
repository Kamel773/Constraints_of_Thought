import cadquery as cq
from math import sqrt
base = 1.19143
height = 0.85714
tri_top_y = height
fillet_radius = 0.094286
fillet_outer_diam = 0.214604
flat_top_y = height
hole_diam = 0.094286
extrude_height = 0.085714
p1 = (-base / 2, 0)
p2 = (base / 2, 0)
p3 = (0, height)
trim_offset = 0.07 * height
flat_y = height - trim_offset
flat_dx = base / height * trim_offset / 2
flat_p1 = (-flat_dx, flat_y)
flat_p2 = (flat_dx, flat_y)
triangle = (
    cq.Workplane("XY")
    .moveTo(*p1)
    .lineTo(*p2)
    .lineTo(*flat_p2)
    .lineTo(*flat_p1)
    .close()
)
profile = triangle.extrude(extrude_height)
# Only fillet vertical edges (side edges), avoid zero-length or short top edges
profile = profile.edges(lambda e: abs(e.val().BoundingBox().zlen - extrude_height) < 1e-6 and abs(e.val().BoundingBox().xlen) < base).fillet(fillet_radius)
hole_offset = 0.14
hole_positions = [
    (p1[0] + hole_offset, p1[1] + hole_offset),
    (p2[0] - hole_offset, p2[1] + hole_offset),
    (0, flat_y - hole_offset)
]
for pt in hole_positions:
    profile = profile.faces(">Z").workplane().center(pt[0], pt[1]).hole(hole_diam)
rect_cut_width = 0.28 * base
rect_cut_height = 0.12 * height
rect_cut_x = 0
rect_cut_y = flat_y + rect_cut_height / 2 - 0.01
rect_cut = (
    cq.Workplane("XY")
    .center(rect_cut_x, rect_cut_y)
    .rect(rect_cut_width, rect_cut_height)
    .extrude(extrude_height * 2)
)
solid = profile.cut(rect_cut)
base_hole_center = (0, 0.19 * height)
base_hole_diam = 0.13 * base
solid = (
    solid.faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .center(base_hole_center[0], base_hole_center[1])
    .hole(base_hole_diam)
)
result = solid.translate((0, 0, 0))
result.val().exportStl("MCTS_with_CoT.stl")