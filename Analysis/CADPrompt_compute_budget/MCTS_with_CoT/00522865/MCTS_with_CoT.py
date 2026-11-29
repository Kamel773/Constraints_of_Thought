import cadquery as cq

# Dimensions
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

# Positioning for third rectangles on second rectangle
third_offset_from_end = 0.390573
third_offset_from_side = 0.314204

# Start with base, centered at origin
result = cq.Workplane('XY').box(base_length, base_width, base_height)

# Cut hollow at center of base
hollow_z_offset = (base_height / 2) - (hollow_depth / 2)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(0, 0, -hollow_z_offset)).box(hollow_length, hollow_width, hollow_depth, combine=False)
result = result.cut(cq.Workplane('XY').transformed(offset=(0, 0, (base_height/2) - (hollow_depth/2))).box(hollow_length, hollow_width, hollow_depth))

# Add second rectangle on top, centered
second_z = (base_height / 2) + (second_height / 2)
result = result.union(
    cq.Workplane('XY').transformed(offset=(0, 0, second_z)).box(second_length, second_width, second_height)
)

# Add third rectangle on top of second, offset from one end and one side
third_z = second_z + (second_height / 2) + (third_height / 2)
# The origin of the second rectangle is at (0,0) in XY
third_x = (second_length / 2) - third_offset_from_end - (third_length / 2)
third_y = (second_width / 2) - third_offset_from_side - (third_width / 2)
# First third rectangle
third1 = cq.Workplane('XY').transformed(offset=(third_x, third_y, third_z)).box(third_length, third_width, third_height)
# Mirror across Y axis (opposite side)
third2 = cq.Workplane('XY').transformed(offset=(third_x, -third_y, third_z)).box(third_length, third_width, third_height)
result = result.union(third1).union(third2)

# Translate assembly so that base is centered vertically at its half height (z = base_height/2)
final = result.translate((0, 0, base_height / 2))

final.val().exportStl("MCTS_with_CoT.stl")