import cadquery as cq
rect_length = 0.75
rect_width = 0.664347
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
extrude_depth = rect_width
wp = cq.Workplane("XY")
rect_pts = [
    (0, 0),
    (rect_length, 0),
    (rect_length, rect_width),
    (0, rect_width)
]
trap_left_x = 0
trap_left_y = rect_width
trap_right_x = trap_left_x + trap_base_long
trap_right_y = rect_width
shorter_top_right_x = trap_right_x
shorter_top_right_y = rect_width + trap_height
shorter_top_left_x = trap_right_x - trap_base_short
shorter_top_left_y = rect_width + trap_height
trap_pts = [
    (trap_left_x, trap_left_y),
    (trap_right_x, trap_right_y),
    (shorter_top_right_x, shorter_top_right_y),
    (shorter_top_left_x, shorter_top_left_y)
]
all_pts = rect_pts + trap_pts[::-1]
wp = wp.polyline(all_pts).close()
result = wp.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
