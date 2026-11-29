import cadquery as cq
main_length = 1.1056
main_width = 1.22951
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width
extrude_depth = 0.122951
# Main square solid
main = cq.Workplane("XY").rect(main_length, main_width).extrude(extrude_depth)
# Calculate rectangle centers
left_rect_center_x = -main_length / 2 - rect_length / 2
right_rect_center_x = main_length / 2 + rect_length / 2
rect_center_y = 0
# Add left rectangle solid
left_rect = cq.Workplane("XY").center(left_rect_center_x, rect_center_y).rect(rect_length, rect_height).extrude(extrude_depth)
# Add right rectangle solid
right_rect = cq.Workplane("XY").center(right_rect_center_x, rect_center_y).rect(rect_length, rect_height).extrude(extrude_depth)
# Combine all
result = main.union(left_rect).union(right_rect)
result.val().exportStl("MCTS_with_Const.stl")