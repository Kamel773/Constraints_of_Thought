import cadquery as cq

main_length = 0.75
main_width = 0.75
main_height = 0.00195
small_length = 0.281257
small_width = 0.0625

result = cq.Workplane('XY').box(main_length, main_width, main_height)

# The bottom of the small rectangle should start halfway up the main rectangle (in Y)
# Main rectangle center is at (0,0). Right edge is at x=+main_length/2
# Small rectangle should be attached to this right edge, with its bottom at y=0 (halfway up main rect), so its center y is +small_width/2
small_center_x = main_length / 2 + small_length / 2
small_center_y = 0 + small_width / 2

small_rect = cq.Workplane('XY').transformed(offset=(small_center_x, small_center_y, 0)).box(small_length, small_width, main_height)

result = result.union(small_rect)

result.val().exportStl("MCTS_with_Const.stl")
