import cadquery as cq

base_length = 1.5
base_width = 1.2
base_height = 0.147638

pocket_length = 0.975
pocket_width = 0.675
pocket_depth = 0.11811

second_length = 1.25274
second_width = 0.982742
second_height = 0.041339

third_length = 0.059055
third_width = 0.11811
third_height = 0.088583

offset_end = 0.390573
offset_side = 0.314204

result = cq.Workplane("XY").box(base_length, base_width, base_height)

result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").rect(pocket_length, pocket_width).cutBlind(-pocket_depth)

second_z = base_height / 2 + second_height / 2
result = result.workplane(offset=second_z).box(second_length, second_width, second_height)

third_x = - (second_length / 2) + offset_end + third_length / 2
third_y = - (second_width / 2) + offset_side + third_width / 2
third_z = second_z + second_height / 2 + third_height / 2
result = result.workplane(offset=third_z).transformed(offset=(third_x, third_y, 0)).box(third_length, third_width, third_height)

third_y_mirror = (second_width / 2) - offset_side - third_width / 2
result = result.workplane(offset=third_z).transformed(offset=(third_x, third_y_mirror, 0)).box(third_length, third_width, third_height)

assembly_z_shift = base_height / 2
result = result.translate((0, 0, assembly_z_shift))

result.val().exportStl("MCTS_with_CoT.stl")