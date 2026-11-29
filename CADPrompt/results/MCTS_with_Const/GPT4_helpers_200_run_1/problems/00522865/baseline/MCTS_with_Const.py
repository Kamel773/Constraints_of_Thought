import cadquery as cq
base_length = 1.5
base_width = 1.2
base_height = 0.147638
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583
third_from_end = 0.390573
third_from_side = 0.314204
# Create the base box
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Cut hollow from the top face
result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").rect(hollow_length, hollow_width).cutBlind(hollow_depth)
# Add second box on top
second_z = base_height / 2 + second_height / 2
result = result.workplane(offset=second_z).box(second_length, second_width, second_height, centered=(True, True, True))
# Add third feature: two boxes on the top face of the second box
third_z = second_z + (second_height / 2) + (third_height / 2)
offset_x = (second_length / 2) - third_from_end - (third_length / 2)
offset_y = (second_width / 2) - third_from_side - (third_width / 2)
result = result.workplane(offset=third_z).center(offset_x, offset_y).box(third_length, third_width, third_height, centered=(True, True, True))
result = result.workplane(offset=third_z).center(offset_x, -offset_y).box(third_length, third_width, third_height, centered=(True, True, True))
result.val().exportStl("MCTS_with_Const.stl")