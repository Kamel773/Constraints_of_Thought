import cadquery as cq
# Main rectangle dimensions
main_len = 0.75
main_wid = 0.75
main_h = 0.00195
# Small rectangle dimensions
small_len = 0.281257
small_wid = 0.0625
small_h = main_h
# Create the main rectangle (centered at origin)
main = cq.Workplane('XY').box(main_len, main_wid, main_h)
# Calculate position for the small rectangle
# Attach to right edge (X = +main_len/2 + small_len/2)
# Vertically aligned so its bottom is at Y = (main_wid/2) - (small_wid/2)
small_center_x = (main_len / 2) + (small_len / 2)
small_center_y = (main_wid / 2) - (small_wid / 2)
# Place and create the small rectangle
small = (
    cq.Workplane('XY')
    .transformed(offset=(small_center_x, small_center_y, 0))
    .box(small_len, small_wid, small_h)
)
# Combine both blocks
result = main.union(small)
result.val().exportStl("MCTS_with_Const.stl")