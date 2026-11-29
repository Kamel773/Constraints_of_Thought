import cadquery as cq

length = 1.48234
width = 0.413495
height = 0.039009
right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044
left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171
x_shift = 0.008832
z_shift = height / 2
result = cq.Workplane("XY").box(length, width, height)
right_cutout_center_x = (length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_center_y = 0
result = result.faces(">Z").workplane()
result = result.center(right_cutout_center_x, right_cutout_center_y)
result = result.rect(right_cutout_length, right_cutout_width, centered=True)
result = result.cutBlind(-height)
left_cutout_center_x = -(length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_center_y = 0
result = result.faces(">Z").workplane()
result = result.center(left_cutout_center_x, left_cutout_center_y)
result = result.rect(left_cutout_length, left_cutout_width, centered=True)
result = result.cutBlind(-height)
result = result.translate((x_shift, 0, z_shift))
result.val().exportStl("MCTS_with_Const.stl")