import cadquery as cq
base_length = 0.676776
thickness = 0.20312
extrude_depth = 0.75
translate_x = -0.349931
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704
center_base_len = base_length / 3
side_base_len = (base_length - center_base_len) / 2
x0 = 0
x1 = side_base_len
x2 = x1 + center_base_len / 2
x3 = x1 + center_base_len
x4 = x3 + side_base_len / 2
x5 = base_length
profile_pts = [
    (0, 0),
    (side_base_len/2, peak1),
    (side_base_len, trough1),
    (side_base_len + center_base_len/2, peak2),
    (side_base_len + center_base_len, trough2),
    ((side_base_len + center_base_len + base_length)/2, peak3),
    (base_length, 0)
]
wp = cq.Workplane("XY")
mountain_profile = wp.polyline(profile_pts).close()
solid = mountain_profile.extrude(thickness)
solid = solid.translate((translate_x, 0, 0))
result = solid
result.val().exportStl("MCTS_with_Const.stl")