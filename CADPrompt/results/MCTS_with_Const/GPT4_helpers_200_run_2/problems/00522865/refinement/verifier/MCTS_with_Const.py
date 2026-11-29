import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 1.2
base_height = 0.147638
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
pad2_length = 1.25274
pad2_width = 0.982742
pad2_height = 0.041339
block_length = 0.059055
block_width = 0.11811
block_height = 0.088583
block_offset_x = 0.390573
block_offset_y = 0.314204

# 1. Create base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Cut centered hollow
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(hollow_length, hollow_width).cutBlind(-hollow_depth)

# 3. Add second rectangle (pad) on top of base, centered
pad2_z_offset = (base_height / 2) + (pad2_height / 2)
result = result.union(
    cq.Workplane("XY").transformed(offset=(0, 0, pad2_z_offset)).box(pad2_length, pad2_width, pad2_height)
)

# 4. Add first small block on top of pad2, at specified offset from pad2 edge
# Pad2 center to block center (X): (pad2_length / 2) - block_offset_x - (block_length / 2)
# Pad2 center to block center (Y): (pad2_width / 2) - block_offset_y - (block_width / 2)
block1_x = (pad2_length / 2) - block_offset_x - (block_length / 2)
block1_y = (pad2_width / 2) - block_offset_y - (block_width / 2)
block_z_offset = (base_height + pad2_height) / 2 + (block_height / 2)

block1 = cq.Workplane("XY").transformed(offset=(block1_x, block1_y, pad2_z_offset + (pad2_height / 2) + (block_height / 2))).box(block_length, block_width, block_height)

# 5. Mirror block on opposite side (mirror X coordinate)
block2 = cq.Workplane("XY").transformed(offset=(-block1_x, block1_y, pad2_z_offset + (pad2_height / 2) + (block_height / 2))).box(block_length, block_width, block_height)

# 6. Union blocks to result
result = result.union(block1).union(block2)

# 7. Translate so base is centered vertically at its half height
result = result.translate((0, 0, base_height / 2))

result.val().exportStl("MCTS_with_Const.stl")
