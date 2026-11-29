import cadquery as cq

# Dimensions
l_sq = 1.1056
w_sq = 1.22951
l_rect = 1.76342
w_rect = 0.368852
extrude_depth = 0.122951

sq_x = l_sq
sq_y = w_sq
rect_x = l_rect
rect_y = w_rect
left_x = -(sq_x/2 + rect_x/2)
right_x = (sq_x/2 + rect_x/2)

# Create the main square and rectangles as separate solids, then combine
main_sq = cq.Workplane('XY').rect(sq_x, sq_y).extrude(extrude_depth)
left_rect = cq.Workplane('XY').rect(rect_x, rect_y).translate((left_x, 0, 0)).extrude(extrude_depth)
right_rect = cq.Workplane('XY').rect(rect_x, rect_y).translate((right_x, 0, 0)).extrude(extrude_depth)

# Combine all solids with union
result = main_sq.union(left_rect).union(right_rect)

# Export the result
result.val().exportStl('CoV.stl')