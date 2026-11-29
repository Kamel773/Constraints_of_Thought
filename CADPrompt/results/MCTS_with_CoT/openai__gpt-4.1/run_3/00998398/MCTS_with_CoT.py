import cadquery as cq

extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

p0 = (0, top_height)
p1 = (-mid_length/2 + mid_shift, 0)
p2 = (-bottom_length/2 + bottom_shift, -bottom_height)
p3 = (bottom_length/2 + bottom_shift, -bottom_height)
p4 = (mid_length/2 + mid_shift, 0)
pentagon_pts = [p0, p1, p2, p3, p4]

wp = cq.Workplane("XY").polyline(pentagon_pts).close()
solid = wp.extrude(extrude_length)
vertical_edges = solid.edges("|Z")
result = vertical_edges.fillet(0.008)
result.val().exportStl("MCTS_with_CoT.stl")