import cadquery as cq
main_len = 0.75
main_wid = 0.75
main_h = 0.00195
small_len = 0.281257
small_wid = 0.0625
small_h = main_h
main = cq.Workplane('XY').box(main_len, main_wid, main_h)
small_center_x = (main_len / 2) + (small_len / 2)
small_center_y = 0  # Centered vertically, as 'starting halfway up' means center aligned
small = cq.Workplane('XY').transformed(offset=(small_center_x, small_center_y, 0)).box(small_len, small_wid, small_h)
result = main.union(small)
result.val().exportStl("MCTS_with_Const.stl")