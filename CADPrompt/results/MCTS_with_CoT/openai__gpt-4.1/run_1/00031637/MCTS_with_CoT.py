import cadquery as cq
main_length = 1.05964
main_width = 0.56859
main_height = 0.26362
cutout_length = main_length / 4
cutout_width = main_width
cutout_height = main_height * 0.75
body = cq.Workplane('XY').box(main_length, main_width, main_height, centered=(True, True, False))
cutout_origin_x = main_length / 2 - cutout_length / 2
cutout_origin_y = 0
cutout_origin_z = 0
cutout = cq.Workplane('XY').transformed(offset=(cutout_origin_x, cutout_origin_y, cutout_origin_z)).box(cutout_length, cutout_width, cutout_height, centered=(True, True, False))
result = body.cut(cutout)
result.val().exportStl("MCTS_with_CoT.stl")