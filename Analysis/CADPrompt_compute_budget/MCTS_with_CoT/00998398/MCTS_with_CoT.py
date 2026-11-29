import cadquery as cq
import math
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
verts = [
    (0, top_height),
    (-mid_length/2 + mid_shift, 0),
    (-bottom_length/2 + bottom_shift, -bottom_height),
    (bottom_length/2 + bottom_shift, -bottom_height),
    (mid_length/2 + mid_shift, 0)
]
wp = cq.Workplane("XY").polyline(verts).close()
solid = wp.extrude(extrude_length)
fillet_radius = 0.01
solid = solid.edges("|Z").fillet(fillet_radius)
solid.val().exportStl("MCTS_with_CoT.stl")