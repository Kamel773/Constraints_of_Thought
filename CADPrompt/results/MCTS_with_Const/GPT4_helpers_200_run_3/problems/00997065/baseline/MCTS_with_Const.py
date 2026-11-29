import cadquery as cq
main_length = 1.1056
main_width = 1.22951
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width
extrude_depth = 0.122951
wp = cq.Workplane('XY')
main = wp.rect(main_length, main_width).extrude(extrude_depth)
left_center_x = -main_length / 2
left_center_y = 0
right_center_x = main_length / 2
right_center_y = 0
left_rect = cq.Workplane('XY').center(left_center_x, left_center_y).rect(rect_width, rect_length).extrude(extrude_depth)
right_rect = cq.Workplane('XY').center(right_center_x, right_center_y).rect(rect_width, rect_length).extrude(extrude_depth)
result = main.union(left_rect).union(right_rect)
result.val().exportStl("MCTS_with_Const.stl")