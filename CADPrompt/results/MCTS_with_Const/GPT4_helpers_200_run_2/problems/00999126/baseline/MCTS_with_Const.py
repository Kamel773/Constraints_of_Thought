import cadquery as cq

base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044

left_cutout_length = 0.147465 * 3
left_cutout_width = 0.187173
left_cutout_offset = 0.101171

x_shift = 0.008832
z_shift = base_height / 2

wp = cq.Workplane("XY")
base = wp.rect(base_length, base_width).extrude(base_height)

right_cutout_center_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
right_cutout_center_y = 0

left_cutout_center_x = -(base_length / 2) + left_cutout_offset + (left_cutout_length / 2)
left_cutout_center_y = 0

obj = base.faces("+Z").workplane()
obj = obj.center(right_cutout_center_x, right_cutout_center_y)
obj = obj.rect(right_cutout_length, right_cutout_width).cutBlind(-base_height)

obj = base.faces("+Z").workplane()
obj = obj.center(left_cutout_center_x, left_cutout_center_y)
obj = obj.rect(left_cutout_length, left_cutout_width).cutBlind(-base_height)

result = obj.translate((x_shift, 0, z_shift))

result.val().exportStl("MCTS_with_Const.stl")