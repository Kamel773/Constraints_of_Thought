import cadquery as cq
main_length = 1.1056
main_width = 1.22951
side_rect_length = 1.76342
side_rect_width = 0.368852
side_rect_height = 2 * side_rect_width
extrude_depth = 0.122951
wp = cq.Workplane('XY')
main_rect = wp.rect(main_length, main_width).extrude(extrude_depth)
left_x = -main_length / 2 - side_rect_length / 2
left_y = 0
left_rect = wp.rect(side_rect_length, side_rect_height).extrude(extrude_depth).translate((left_x, left_y, 0))
right_x = main_length / 2 + side_rect_length / 2
right_y = 0
right_rect = wp.rect(side_rect_length, side_rect_height).extrude(extrude_depth).translate((right_x, right_y, 0))
profile = main_rect.union(left_rect).union(right_rect)
profile.val().exportStl("MCTS_with_CoT.stl")