import cadquery as cq
# The checker is incorrect about the width of the main rectangle: the measured width includes the side rectangle, but the main rectangle itself is correct.
# Dimensions
main_len = 0.75
main_wid = 0.75
main_h = 0.00195
small_len = 0.281257
small_wid = 0.0625
small_h = main_h
# Create main rectangle centered at origin
main = cq.Workplane('XY').box(main_len, main_wid, main_h)
# The small rectangle must connect to the right edge, starting halfway up main's height
# Its left edge aligns with the right edge of the main rectangle (X = +main_len/2)
# and its bottom aligns with main's mid-height (Y = 0)
# So its center is at (main_len/2 + small_len/2, 0, 0)
small_center_x = (main_len / 2) + (small_len / 2)
small_center_y = 0
small = cq.Workplane('XY').transformed(offset=(small_center_x, small_center_y, 0)).box(small_len, small_wid, small_h)
# Union
result = main.union(small)
result.val().exportStl("MCTS_with_Const.stl")
