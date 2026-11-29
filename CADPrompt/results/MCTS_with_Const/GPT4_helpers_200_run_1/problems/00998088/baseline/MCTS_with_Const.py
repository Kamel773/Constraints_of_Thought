import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034
cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

result = cq.Workplane('XY').rect(main_length, main_width).extrude(main_height)

x_offset = (main_length / 2) - (cutout_length / 2)
y_offset = 0

for sign in [+1, -1]:
    x_c = sign * x_offset
    cut_profile = (
        cq.Workplane("XY")
        .center(x_c, y_offset)
        .rect(cutout_length, cutout_width)
        .extrude(main_height + 0.001)
        .edges()
        .fillet(fillet_radius)
    )
    result = result.cut(cut_profile)

result.val().exportStl("MCTS_with_Const.stl")