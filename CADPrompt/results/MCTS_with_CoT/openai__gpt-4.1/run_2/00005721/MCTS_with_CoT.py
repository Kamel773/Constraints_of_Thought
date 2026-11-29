import cadquery as cq
import math
base = 1.5
height = 0.73113
extrude_depth = 0.00472
fillet_radius = 0.02
x_offset = 0.35 * base
p1 = (-base/2, 0)
p2 = (base/2, 0)
p3 = (x_offset, height)
tri = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
)
solid = tri.extrude(extrude_depth)
solid = solid.edges("|Z").fillet(fillet_radius)
solid.val().exportStl("MCTS_with_CoT.stl")