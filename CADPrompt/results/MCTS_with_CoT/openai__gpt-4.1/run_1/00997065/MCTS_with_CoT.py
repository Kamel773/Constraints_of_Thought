import cadquery as cq

square_length = 1.1056
square_width = 1.22951
rect_length = 1.76342
rect_width = 0.368852
rect_height = rect_width * 2
extrude_depth = 0.122951

# Create the base square and extrude
result = cq.Workplane('XY').rect(square_length, square_width).extrude(extrude_depth)

# Left rectangle
dx_left = -square_length / 2 - rect_length / 2
left_rect = cq.Workplane('XY').center(dx_left, 0).rect(rect_length, rect_height).extrude(extrude_depth)

# Right rectangle
dx_right = square_length / 2 + rect_length / 2
right_rect = cq.Workplane('XY').center(dx_right, 0).rect(rect_length, rect_height).extrude(extrude_depth)

# Combine all solids
combined = result.union(left_rect).union(right_rect)

combined.val().exportStl("MCTS_with_CoT.stl")