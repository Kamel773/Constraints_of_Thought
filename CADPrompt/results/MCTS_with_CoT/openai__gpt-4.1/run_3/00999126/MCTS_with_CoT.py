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

right_cutout_center_x = (base_length / 2) - right_cutout_offset - (right_cutout_length / 2)
left_cutout_center_x = -(base_length / 2) + left_cutout_offset + (left_cutout_length / 2)

solid = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

solid = solid.faces("<Z").workplane()
solid = solid.pushPoints([(right_cutout_center_x, 0)]).rect(right_cutout_length, right_cutout_width, forConstruction=False, centered=True)
solid = solid.pushPoints([(left_cutout_center_x, 0)]).rect(left_cutout_length, left_cutout_width, forConstruction=False, centered=True)
solid = solid.cutBlind(-base_height)

solid = solid.translate((0.008832, 0, base_height/2))

solid.val().exportStl("MCTS_with_CoT.stl")