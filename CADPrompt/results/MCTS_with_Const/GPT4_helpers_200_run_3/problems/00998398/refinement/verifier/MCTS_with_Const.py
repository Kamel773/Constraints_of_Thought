import cadquery as cq
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_len = 0.75
# Define pentagon points in order
p_top = (0, top_height)
p_mid_left = (-mid_length/2 + mid_shift, 0)
p_bot_left = (-bottom_length/2 + bottom_shift, -bottom_height)
p_bot_right = (bottom_length/2 + bottom_shift, -bottom_height)
p_mid_right = (mid_length/2 + mid_shift, 0)
pentagon_pts = [p_top, p_mid_left, p_bot_left, p_bot_right, p_mid_right]
# Close the pentagon and extrude
result = cq.Workplane("XY").polyline(pentagon_pts).close().extrude(extrude_len)
result.val().exportStl("MCTS_with_Const.stl")
