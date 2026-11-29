import cadquery as cq

base_length = 1.48234
base_width = 0.413495
base_height = 0.039009

right_cutout_length = 0.147465
right_cutout_width = 0.183609
right_cutout_offset = 0.115044

left_cutout_length = 0.320737
left_cutout_width = 0.187173
left_cutout_offset = 0.101171

base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

right_cutout_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
left_cutout_x = (-base_length / 2) + left_cutout_offset + (left_cutout_length / 2)

base = base.faces(">Z").workplane().center(right_cutout_x, 0).rect(right_cutout_length, right_cutout_width, centered=True).cutBlind(-base_height)
base = base.faces(">Z").workplane().center(left_cutout_x, 0).rect(left_cutout_length, left_cutout_width, centered=True).cutBlind(-base_height)

result = base.translate((0.008832, 0, base_height / 2))

result.val().exportStl("MCTS_with_Const.stl")
