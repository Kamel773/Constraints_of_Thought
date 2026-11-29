import cadquery as cq
import math
cyl_diam = 0.375
cyl_radius = cyl_diam / 2
cyl_height = 0.691189
slice_top_len = 0.208765
circumference = math.pi * cyl_diam
arc_theta = slice_top_len / circumference * 2 * math.pi
extend = 0.1
cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)
wedge = (
    cq.Workplane("XY")
    .polarArray(cyl_radius + extend, 0, math.degrees(arc_theta), 2)
    .rect(2 * (cyl_radius + extend), cyl_height, centered=(True, False))
    .extrude(cyl_height)
)
wedge = wedge.rotate((0, 0, 0), (0, 0, 1), 90 - math.degrees(arc_theta) / 2)
wedge = wedge.translate((0, 0, cyl_height / 2))
wedge = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(cyl_radius + extend, 0)
    .radiusArc((math.cos(arc_theta) * (cyl_radius + extend), math.sin(arc_theta) * (cyl_radius + extend)), (cyl_radius + extend))
    .lineTo(0, 0)
    .close()
    .extrude(cyl_height)
)
result = cyl.cut(wedge)
result.val().exportStl("MCTS_with_Const.stl")
