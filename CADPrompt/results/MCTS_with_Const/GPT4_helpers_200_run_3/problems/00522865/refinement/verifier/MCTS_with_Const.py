import cadquery as cq
base_length = 1.5
base_width = 1.2
base_height = 0.147638
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
rect2_length = 1.25274
rect2_width = 0.982742
rect2_height = 0.041339
rect3_length = 0.059055
rect3_width = 0.11811
rect3_height = 0.088583
rect3_offset_x = 0.390573
rect3_offset_y = 0.314204
# Create rectangular base
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Cut hollow in center
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").rect(hollow_length, hollow_width).cutBlind(-hollow_depth)
# Add second rectangle on top of base, centered
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").box(rect2_length, rect2_width, rect2_height)
# Position for third rectangle (relative to second rectangle's center)
third_rect_x = (rect2_length / 2) - rect3_offset_x - (rect3_length / 2)
third_rect_y = (rect2_width / 2) - rect3_offset_y - (rect3_width / 2)
# Add first third-rectangle on top of second rectangle at offset
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").center(third_rect_x, third_rect_y).box(rect3_length, rect3_width, rect3_height)
# Mirror third rectangle to opposite side along X axis
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").center(-third_rect_x, third_rect_y).box(rect3_length, rect3_width, rect3_height)
# Translate so base's center is at Z=0
result = result.translate((0, 0, -base_height / 2))
result.val().exportStl("MCTS_with_Const.stl")