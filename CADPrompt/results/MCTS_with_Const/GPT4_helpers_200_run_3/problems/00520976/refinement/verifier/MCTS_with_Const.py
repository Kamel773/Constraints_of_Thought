import cadquery as cq
main_size = 0.75
main_height = 0.25
small_size = 0.15
cut_depth = 0.5
main_block = cq.Workplane("XY").rect(main_size, main_size).extrude(main_height)
small_corner_x = (main_size / 2) - (small_size / 2)
small_corner_y = (main_size / 2) - (small_size / 2)
result = (
    main_block
    .faces(">Z")
    .workplane(origin=(small_corner_x, small_corner_y, main_height))
    .rect(small_size, small_size)
    .cutBlind(-cut_depth)
)
result.val().exportStl("MCTS_with_Const.stl")