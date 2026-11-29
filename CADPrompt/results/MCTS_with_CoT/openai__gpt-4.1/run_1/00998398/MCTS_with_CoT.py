import cadquery as cq

extrude_len = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

v1 = (0, top_height)
v2 = (-mid_length/2 + mid_shift, 0)
v3 = (-bottom_length/2 + bottom_shift, -bottom_height)
v4 = (bottom_length/2 + bottom_shift, -bottom_height)
v5 = (mid_length/2 + mid_shift, 0)

pentagon_pts = [v1, v2, v3, v4, v5]

result = (
    cq.Workplane("XY")
    .polyline(pentagon_pts)
    .close()
    .extrude(extrude_len)
)

result = result.edges("<Z").fillet(0.01)

result.val().exportStl("MCTS_with_CoT.stl")