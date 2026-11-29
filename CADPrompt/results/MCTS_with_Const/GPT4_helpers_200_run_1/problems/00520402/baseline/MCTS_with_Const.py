import cadquery as cq
import math
height = 0.75
outer_diam = 0.078575
inner_diam = 0.058318
cut_diam = 0.078654
outer_cyl = cq.Workplane("XY").circle(outer_diam/2).extrude(height)
inner_cyl = cq.Workplane("XY").circle(inner_diam/2).extrude(height)
hollow_cyl = outer_cyl.cut(inner_cyl)
semi_circle = (
    cq.Workplane("YZ")
    .moveTo(0, -cut_diam/2)
    .threePointArc((cut_diam/2, 0), (0, cut_diam/2))
    .lineTo(0, -cut_diam/2)
    .close()
    .extrude(outer_diam)
)
semi_cyl_cut = semi_circle.translate((0, 0, height/2 - (outer_diam/2)))
result = hollow_cyl.cut(semi_cyl_cut)
result.val().exportStl("MCTS_with_Const.stl")