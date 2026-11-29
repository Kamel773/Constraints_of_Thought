import cadquery as cq
# Main square dimensions
main_length = 1.1056
main_width = 1.22951
# Rectangle dimensions
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width  # 0.737704
# Extrusion depth
extrude_depth = 0.122951
# Calculate centers
main_x_min = -main_length / 2
main_x_max = main_length / 2
main_y_min = -main_width / 2
main_y_max = main_width / 2
# Rectangle centers (left and right)
left_rect_center_x = main_x_min - rect_length / 2
right_rect_center_x = main_x_max + rect_length / 2
rect_center_y = 0
# Start sketch
wp = cq.Workplane("XY")
# Draw main square
wp = wp.moveTo(main_x_min, main_y_min).lineTo(main_x_max, main_y_min).lineTo(main_x_max, main_y_max).lineTo(main_x_min, main_y_max).close()
# Draw left rectangle
left_rect_x0 = left_rect_center_x - rect_length / 2
left_rect_x1 = left_rect_center_x + rect_length / 2
left_rect_y0 = -rect_height / 2
left_rect_y1 = rect_height / 2
wp = wp.moveTo(left_rect_x0, left_rect_y0).lineTo(left_rect_x1, left_rect_y0).lineTo(left_rect_x1, left_rect_y1).lineTo(left_rect_x0, left_rect_y1).close()
# Draw right rectangle
right_rect_x0 = right_rect_center_x - rect_length / 2
right_rect_x1 = right_rect_center_x + rect_length / 2
right_rect_y0 = -rect_height / 2
right_rect_y1 = rect_height / 2
wp = wp.moveTo(right_rect_x0, right_rect_y0).lineTo(right_rect_x1, right_rect_y0).lineTo(right_rect_x1, right_rect_y1).lineTo(right_rect_x0, right_rect_y1).close()
# Extrude
result = wp.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")