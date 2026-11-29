import cadquery as cq
main_size = 0.75
main_height = 0.25
small_size = 0.15
cut_depth = 0.5
# Step 1: Main solid
result = cq.Workplane("XY").rect(main_size, main_size).extrude(main_height)
# Step 2: Position for small square so its top-right corner coincides with main's top-right corner
# The top-right corner of the main square is at (main_size/2, main_size/2)
# The center of the small square needs to be offset by (-small_size/2, -small_size/2) from that corner
small_center_x = (main_size/2) - (small_size/2)/2
small_center_y = (main_size/2) - (small_size/2)/2
result = result.faces("+Z").workplane(origin=(small_center_x, small_center_y, main_height)).rect(small_size, small_size).cutBlind(-cut_depth)
result.val().exportStl("MCTS_with_Const.stl")
