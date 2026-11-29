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
# Create the base box centered at (0,0,0)
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Cut hollow from the top face (centered)
hollow_top_face_z = base_height / 2
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").rect(hollow_length, hollow_width).cutBlind(-hollow_depth)
# Add second rectangle on top, centered
second_box_z = base_height / 2 + second_height / 2
result = result.workplane(offset=second_box_z).box(second_length, second_width, second_height, centered=(True, True, True))
# Positions for third rectangle, relative to second rectangle center
offset_x = (second_length / 2) - third_from_end - (third_length / 2)
offset_y = (second_width / 2) - third_from_side - (third_width / 2)
third_box_z = second_box_z + (second_height / 2) + (third_height / 2)
# First third rectangle
result = result.workplane(offset=third_box_z).center(offset_x, offset_y).box(third_length, third_width, third_height, centered=(True, True, True))
# Mirror the third rectangle to the opposite side (mirror across Y=0)
result = result.workplane(offset=third_box_z).center(offset_x, -offset_y).box(third_length, third_width, third_height, centered=(True, True, True))
# Translate assembly so that the base is centered vertically at its half height
result = result.translate((0, 0, base_height / 2))
result.val().exportStl("MCTS_with_Const.stl")