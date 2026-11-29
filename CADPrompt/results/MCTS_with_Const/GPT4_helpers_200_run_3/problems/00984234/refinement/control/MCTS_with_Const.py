import cadquery as cq

main_length = 0.982759
main_width = 0.124138
main_height = 0.827586
cut_length = 0.444828
cut_width = main_width
translate_z = 0.077586

# Create the main block
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Cut bottom left corner
bl_x = -main_length / 2 + cut_length / 2
bl_y = -main_width / 2 + cut_width / 2
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(bl_x, bl_y, 0))
    .rect(cut_length, cut_width)
    .cutBlind(main_height)
)

# Cut bottom right corner
br_x = main_length / 2 - cut_length / 2
br_y = -main_width / 2 + cut_width / 2
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(br_x, br_y, 0))
    .rect(cut_length, cut_width)
    .cutBlind(main_height)
)

# Translate in Z
result = result.translate((0, 0, translate_z))

result.val().exportStl("MCTS_with_Const.stl")
