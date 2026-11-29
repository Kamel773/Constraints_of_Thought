import cadquery as cq

# Dimensions
main_length = 0.75
main_width = 0.75
main_height = 0.00195
small_length = 0.281257
small_width = 0.0625

# Create the main rectangle
result = cq.Workplane('XY').box(main_length, main_width, main_height)

# Calculate position for the smaller rectangle
# The main rectangle is centered at (0,0) in XY
# Its right edge x = main_length/2
# The small rectangle should be attached to this edge, and its bottom aligns halfway up the height of the main rectangle
small_center_x = main_length / 2 + small_length / 2
small_center_y = main_width / 2 - (small_width / 2)

# Add the smaller rectangle
result = result.union(
    cq.Workplane('XY').transformed(offset=(small_center_x, small_center_y, 0))
    .box(small_length, small_width, main_height)
)

# Export
result.val().exportStl("MCTS_with_Const.stl")