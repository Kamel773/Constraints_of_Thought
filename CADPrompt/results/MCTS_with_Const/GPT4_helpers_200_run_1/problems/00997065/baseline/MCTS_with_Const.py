import cadquery as cq
# Dimensions
square_len = 1.1056
square_wid = 1.22951
rect_len = 1.76342
rect_wid = 0.368852
rect_height = 0.737704
extrude_depth = 0.122951
# Rectangle positions
half_square_len = square_len / 2
half_square_wid = square_wid / 2
half_rect_len = rect_len / 2
half_rect_wid = rect_wid / 2
half_rect_height = rect_height / 2
# Start sketch on XY
wp = cq.Workplane("XY")
# Main square (centered at origin)
profile = wp.rect(square_len, square_wid)
# Left rectangle: center on left edge
left_rect_center_x = -half_square_len - half_rect_len  # Rectangle sticks out from left edge
left_rect_center_y = 0
profile = profile.rect(rect_len, rect_height).center(left_rect_center_x, left_rect_center_y)
# Back to origin to add right rectangle
profile = profile.center(-left_rect_center_x, -left_rect_center_y)
# Right rectangle: center on right edge
right_rect_center_x = half_square_len + half_rect_len
right_rect_center_y = 0
profile = profile.rect(rect_len, rect_height).center(right_rect_center_x, right_rect_center_y)
# Go back to origin for extrusion
profile = profile.center(-right_rect_center_x, -right_rect_center_y)
# Combine all into one closed profile
sketch = profile
# Extrude
result = sketch.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")