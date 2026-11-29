import cadquery as cq
main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586
cut_length = 0.444828
cut_width = main_width
# Start with main solid
result = cq.Workplane("XY").rect(main_length, main_width).extrude(extrude_height)
# Left bottom cut
left_cut = cq.Workplane("XY").center(-main_length/2 + cut_length/2, -main_width/2 + cut_width/2).rect(cut_length, cut_width).extrude(extrude_height + 1)
# Right bottom cut
right_cut = cq.Workplane("XY").center(main_length/2 - cut_length/2, -main_width/2 + cut_width/2).rect(cut_length, cut_width).extrude(extrude_height + 1)
# Cut both
result = result.cut(left_cut).cut(right_cut)
# Shift by 0.077586 in Z
result = result.translate((0, 0, 0.077586))
result.val().exportStl("MCTS_with_CoT.stl")