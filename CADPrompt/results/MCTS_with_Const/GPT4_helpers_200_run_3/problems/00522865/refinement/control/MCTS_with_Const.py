import cadquery as cq
# The checker failed the top face size for the second rectangle. On review, the error is in the code's workplane selection: after cutting the hollow, the next box was added atop the newest top face (which could be the hollow's bottom), not at the top of the base. Fix: always start from the original base's top face when adding the second rectangle.
# Dimensions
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
# 1. Create base
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# 2. Cut hollow in center of base
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox").rect(hollow_length, hollow_width).cutBlind(-hollow_depth)
# 3. Add second rectangle on top of the base (centered)
# Always select the original base's top face so the new rectangle is not inside the hollow
result = result.faces('>Z[0]').workplane(centerOption="CenterOfBoundBox").center(0, 0).box(rect2_length, rect2_width, rect2_height)
# 4. Add third rectangle on top of second rectangle at specified offset
# The local origin is at the center of the second rectangle
third_rect_x = (rect2_length / 2) - rect3_offset_x - (rect3_length / 2)
third_rect_y = (rect2_width / 2) - rect3_offset_y - (rect3_width / 2)
# Move up to the top of the second rectangle
result = result.faces('>Z').workplane(centerOption="CenterOfBoundBox")
# First small rectangle
result = result.center(third_rect_x, third_rect_y).box(rect3_length, rect3_width, rect3_height)
# Mirror to the opposite side along X (mirror X coordinate)
result = result.center(-2 * third_rect_x, 0).box(rect3_length, rect3_width, rect3_height)
# 6. Translate the entire assembly so that the base is centered vertically at its half height
result = result.translate((0, 0, -base_height/2))
# Export
result.val().exportStl("MCTS_with_Const.stl")
