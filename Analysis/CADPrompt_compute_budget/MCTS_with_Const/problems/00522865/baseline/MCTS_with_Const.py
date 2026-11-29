import cadquery as cq
# Dimensions
base_len = 1.5
base_wid = 1.2
base_ht = 0.147638
hollow_len = 0.975
hollow_wid = 0.675
hollow_dep = 0.11811
second_len = 1.25274
second_wid = 0.982742
second_ht = 0.041339
third_len = 0.059055
third_wid = 0.11811
third_ht = 0.088583
third_off_end = 0.390573
third_off_side = 0.314204
# Base
result = cq.Workplane("XY").box(base_len, base_wid, base_ht)
# Cut hollow
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").rect(hollow_len, hollow_wid).cutBlind(-hollow_dep)
# Add second rectangle on top, centered
second_z = base_ht/2 + second_ht/2
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").box(second_len, second_wid, second_ht)
# Compute positions for third rectangles (relative to second rectangle top)
third_x = -second_len/2 + third_off_end + third_len/2
third_y = -second_wid/2 + third_off_side + third_wid/2
third_z = second_ht/2 + third_ht/2
# Add first third rectangle
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").transformed(offset=(third_x, third_y, third_z)).box(third_len, third_wid, third_ht)
# Mirror for the second third rectangle (across Y axis of second rectangle)
mirror_y = second_wid/2 - third_off_side - third_wid/2
if abs(mirror_y - third_y) > 1e-6:
    other_y = -third_y
else:
    other_y = -third_y
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").transformed(offset=(third_x, other_y, third_z)).box(third_len, third_wid, third_ht)
# Final translation: center base vertically at half height
result = result.translate((0, 0, base_ht/2))
result.val().exportStl("MCTS_with_Const.stl")