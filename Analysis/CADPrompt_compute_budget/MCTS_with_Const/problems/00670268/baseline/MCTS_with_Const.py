import cadquery as cq
import math
large_dia = 0.470339
large_h = 0.75
small_dia = 0.152542
small_h = 0.082627
third_dia = 0.075981
third_h = 0.190678
padding = 0.247881
offset = (large_dia/2) - padding - (small_dia/2)
result = cq.Workplane("XY").circle(large_dia/2).extrude(large_h)
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(0, 0, large_h))
    .center(offset, 0)
    .circle(small_dia/2)
    .extrude(small_h)
)
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(0, 0, large_h + small_h))
    .center(offset, 0)
    .circle(third_dia/2)
    .extrude(third_h)
)
result = result.rotate((0, 0, 0), (0, 1, 0), -90)
result.val().exportStl("MCTS_with_Const.stl")