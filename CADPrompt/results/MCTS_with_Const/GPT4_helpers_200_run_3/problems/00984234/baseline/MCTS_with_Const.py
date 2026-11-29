import cadquery as cq
main_length = 0.982759
main_width = 0.124138
main_height = 0.827586
cut_length = 0.444828
cut_width = main_width
profile = (
    cq.Workplane('XY')
    .rect(main_length, main_width)
    .extrude(main_height)
)
cut1 = (
    cq.Workplane('XY')
    .rect(cut_length, cut_width)
    .extrude(main_height + 1e-3)
    .translate((-(main_length/2 - cut_length/2), -(main_width/2 - cut_width/2), 0))
)
cut2 = (
    cq.Workplane('XY')
    .rect(cut_length, cut_width)
    .extrude(main_height + 1e-3)
    .translate(((main_length/2 - cut_length/2), -(main_width/2 - cut_width/2), 0))
)
result = profile.cut(cut1).cut(cut2)
result = result.translate((0, 0, 0.077586))
result.val().exportStl("MCTS_with_Const.stl")