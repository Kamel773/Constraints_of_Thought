import cadquery as cq
main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586
corner_cut_length = 0.444828
corner_cut_width = main_width
base = cq.Workplane('XY').rect(main_length, main_width).extrude(extrude_height)
cutout1 = cq.Workplane('XY').center(-0.5 * main_length + 0.5 * corner_cut_length, -0.5 * main_width).rect(corner_cut_length, corner_cut_width).extrude(extrude_height + 1)
cutout2 = cq.Workplane('XY').center(0.5 * main_length - 0.5 * corner_cut_length, -0.5 * main_width).rect(corner_cut_length, corner_cut_width).extrude(extrude_height + 1)
result = base.cut(cutout1).cut(cutout2)
result = result.translate((0, 0, 0.077586))
result.val().exportStl("MCTS_with_Const.stl")