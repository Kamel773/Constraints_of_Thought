import cadquery as cq
# Revised per checker feedback:
# - The main square must be 1.1056 x 1.22951 (length x width).
# - The rectangles must be added to the left and right edges, centered vertically (along Y axis).
# - Each rectangle: length 1.76342 (sticks out horizontally), width 0.368852, height = 0.737704 (2x width).
# - Extrude to 0.122951 units.

# Dimensions
square_len = 1.1056      # X direction (horizontal, left-right)
square_wid = 1.22951     # Y direction (vertical, front-back)
rect_len = 1.76342       # Rectangle sticks out horizontally from the edge
rect_wid = 0.368852      # Rectangle thickness (Y dir)
rect_height = 0.737704   # Rectangle height (Y dir)
extrude_depth = 0.122951 # Z direction

half_square_len = square_len / 2
half_square_wid = square_wid / 2
half_rect_len = rect_len / 2
half_rect_height = rect_height / 2

# Start sketch
profile = cq.Workplane("XY")

# Main square centered at origin
profile = profile.rect(square_len, square_wid)

# Left rectangle: center along Y, left edge at x = -half_square_len
# The rectangle's center is at x = -half_square_len - half_rect_len, y = 0
profile = profile.pushPoints([(-half_square_len - half_rect_len, 0)])
profile = profile.rect(rect_len, rect_height)

# Right rectangle: center along Y, right edge at x = +half_square_len
# The rectangle's center is at x = +half_square_len + half_rect_len, y = 0
profile = profile.pushPoints([(half_square_len + half_rect_len, 0)])
profile = profile.rect(rect_len, rect_height)

# Extrude the resulting closed profile
result = profile.extrude(extrude_depth)

# Export STL
result.val().exportStl("MCTS_with_Const.stl")
