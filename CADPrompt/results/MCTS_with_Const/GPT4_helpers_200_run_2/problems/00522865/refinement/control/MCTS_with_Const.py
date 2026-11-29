import cadquery as cq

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

# Create base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Cut centered hollow (from top face)
hollow_z_offset = (base_height / 2) - (hollow_depth / 2)
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(hollow_length, hollow_width).cutBlind(-hollow_depth)

# Add second rectangle (pad2) centered on top of base
pad2_z = (base_height / 2) + (pad2_height / 2)
result = result.workplane(offset=pad2_z).center(0, 0).box(pad2_length, pad2_width, pad2_height)

# Calculate positions for small blocks relative to pad2 center
block1_x = (pad2_length / 2) - block_offset_x - (block_length / 2)
block1_y = (pad2_width / 2) - block_offset_y - (block_width / 2)
block_z = (base_height + pad2_height) + (block_height / 2)

# Add first small block
result = result.workplane(offset=block_z).center(block1_x, block1_y).box(block_length, block_width, block_height)

# Add mirrored small block (mirror along X axis)
result = result.workplane(offset=block_z).center(-block1_x, block1_y).box(block_length, block_width, block_height)

# Translate so that base is centered vertically at its half height
result = result.translate((0, 0, base_height / 2))

result.val().exportStl("MCTS_with_Const.stl")
