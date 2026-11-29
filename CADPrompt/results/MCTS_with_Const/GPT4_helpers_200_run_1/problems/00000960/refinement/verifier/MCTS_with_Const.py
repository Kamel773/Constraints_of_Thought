import cadquery as cq

# Dimensions
main_length = 0.75
main_width = 0.75
main_height = 0.00195
small_length = 0.281257
small_width = 0.0625

# Create the main rectangle (centered at origin)
main = cq.Workplane('XY').box(main_length, main_width, main_height)

# The main rectangle's center is at (0,0,0), bottom at z = -main_height/2, top at z = +main_height/2
# Place the small rectangle so it attaches to the right edge, starting halfway up the main rectangle's height (i.e., y = 0)
# The small rectangle should be flush with the right edge (x = main_length/2), centered vertically at y=0
small_center_x = main_length / 2 + small_length / 2
small_center_y = 0
small_center_z = 0  # Same as main rectangle

small = cq.Workplane('XY').transformed(offset=(small_center_x, small_center_y, 0)).box(small_length, small_width, main_height)

result = main.union(small)

result.val().exportStl("MCTS_with_Const.stl")
