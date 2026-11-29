import cadquery as cq

main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586
notch_length = 0.444828
notch_width = main_width
height_adjust = 0.077586

wp = cq.Workplane("XY")
profile = wp.rect(main_length, main_width).extrude(0.001)

bl_notch_center_x = -main_length/2 + notch_length/2
bl_notch_center_y = -main_width/2 + notch_width/2
profile = profile.cut(
    cq.Workplane("XY")
    .center(bl_notch_center_x, bl_notch_center_y)
    .rect(notch_length, notch_width)
    .extrude(0.001)
)

br_notch_center_x = main_length/2 - notch_length/2
br_notch_center_y = -main_width/2 + notch_width/2
profile = profile.cut(
    cq.Workplane("XY")
    .center(br_notch_center_x, br_notch_center_y)
    .rect(notch_length, notch_width)
    .extrude(0.001)
)

solid = profile.extrude(extrude_height)
solid = solid.translate((0, 0, extrude_height/2 + height_adjust))

solid.val().exportStl("MCTS_with_CoT.stl")