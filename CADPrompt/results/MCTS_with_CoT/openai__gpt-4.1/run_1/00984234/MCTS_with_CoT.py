import cadquery as cq

main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586
cutout_length = 0.444828
cutout_width = main_width
center_shift_z = 0.077586

base = cq.Workplane("XY").rect(main_length, main_width, centered=False).extrude(extrude_height)

cutout1 = cq.Workplane("XY").rect(cutout_length, cutout_width, centered=False).extrude(extrude_height)
cutout2 = cq.Workplane("XY").transformed(offset=(main_length - cutout_length, 0, 0)).rect(cutout_length, cutout_width, centered=False).extrude(extrude_height)

result = base.cut(cutout1).cut(cutout2)

center_x = main_length / 2
center_y = main_width / 2
result = result.translate((-center_x, -center_y, center_shift_z))

result.val().exportStl("MCTS_with_CoT.stl")