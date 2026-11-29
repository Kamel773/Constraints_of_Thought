import cadquery as cq
main_size = 0.75
main_height = 0.25
small_size = 0.15
cut_depth = 0.5
result = cq.Workplane("XY").rect(main_size, main_size).extrude(main_height)
small_center_x = (main_size/2) - (small_size/2)
small_center_y = (main_size/2) - (small_size/2)
result = result.faces("+Z").workplane(origin=(small_center_x, small_center_y, main_height)).rect(small_size, small_size).cutBlind(-cut_depth)
result.val().exportStl("MCTS_with_Const.stl")