import cadquery as cq
# Base dimensions
base_length = 1.5
base_width = 1.2
base_height = 0.147638
# Hollow dimensions
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# Second rectangle dimensions
rect2_length = 1.25274
rect2_width = 0.982742
rect2_height = 0.041339
# Third rectangle dimensions
rect3_length = 0.059055
rect3_width = 0.11811
rect3_height = 0.088583
# Offsets for third rectangle from second rectangle's edges
rect3_offset_x = 0.390573
rect3_offset_y = 0.314204
# Create base
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Cut hollow in center
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(hollow_length, hollow_width).cutBlind(-hollow_depth)
# Add second rectangle on top of base (centered)
rect2_z = base_height / 2 + rect2_height / 2
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").center(0, 0).box(rect2_length, rect2_width, rect2_height)
# Add third rectangle on top of second rectangle at specified offset (first instance)
# The local origin is at the center of the second rectangle
rect3_z = rect2_height / 2 + rect3_height / 2
third_rect_x = (rect2_length / 2) - rect3_offset_x - (rect3_length / 2)
third_rect_y = (rect2_width / 2) - rect3_offset_y - (rect3_width / 2)
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").center(third_rect_x, third_rect_y).box(rect3_length, rect3_width, rect3_height)
# Mirror the third rectangle to the opposite side along the X axis (mirror along Y=0)
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").center(-third_rect_x, third_rect_y).box(rect3_length, rect3_width, rect3_height)
# Translate entire assembly so that the base is centered vertically at its half height
# By default, box() centers at (0,0,0); but after all ops, we need to shift so that the base's center is at Z=0
# The base's center is at Z=0, but everything has been built upward, so shift by base_height/2 down
result = result.translate((0, 0, -base_height / 2))
result.val().exportStl("MCTS_with_Const.stl")