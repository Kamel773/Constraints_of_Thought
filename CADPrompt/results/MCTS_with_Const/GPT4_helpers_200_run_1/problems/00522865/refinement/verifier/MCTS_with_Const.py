import cadquery as cq
# Disagreement note: All checker failures are valid; code is revised accordingly.
# Parameters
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
# 1. Create base
base = cq.Workplane("XY").box(base_length, base_width, base_height, centered=(True, True, False))
# 2. Cut hollow in the base (from the top, centered)
hollow_pos_z = base_height - hollow_depth / 2
base = base.faces(">Z").workplane(centerOption="CenterOfBoundBox").rect(hollow_length, hollow_width).cutBlind(-hollow_depth)
# 3. Add second rectangle on top, centered
second_pos_z = base_height + 0  # sits directly on top of base
second = cq.Workplane("XY").center(0, 0).workplane(offset=second_pos_z).box(second_length, second_width, second_height, centered=(True, True, False))
# 4. Add third rectangle (boss) on the second rectangle, at specified offset from end/side
third_top_of_second = base_height + second_height  # top face of second rectangle (relative to base bottom)
third_pos_z = third_top_of_second  # third rectangle sits atop second rectangle
# Compute third rectangle X/Y positions (relative to center of second rectangle)
third_offset_x = (second_length / 2) - third_from_end - (third_length / 2)
third_offset_y = (second_width / 2) - third_from_side - (third_width / 2)
third = cq.Workplane("XY").center(third_offset_x, third_offset_y).workplane(offset=third_pos_z).box(third_length, third_width, third_height, centered=(True, True, False))
# 5. Mirror third rectangle to opposite side (Y axis)
third_mirror = cq.Workplane("XY").center(third_offset_x, -third_offset_y).workplane(offset=third_pos_z).box(third_length, third_width, third_height, centered=(True, True, False))
# 6. Union all parts
result = base.union(second).union(third).union(third_mirror)
# 7. Translate so base is centered vertically at its half height
# Current base is bottom at Z=0, so shift by base_height/2 down
result = result.translate((0,0,-base_height/2))
# Export
result.val().exportStl("MCTS_with_Const.stl")
