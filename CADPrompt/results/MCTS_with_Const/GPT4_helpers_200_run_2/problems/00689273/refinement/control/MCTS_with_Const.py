import cadquery as cq
cyl_diam = 0.651607
cyl_height = 0.325804
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006
# Create cylinder
result = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height)
# Compute block placement: centered in X, centered in Y, slightly raised over the top of the cylinder
block_x = 0
block_y = 0
block_z = cyl_height / 2 + block_height / 2 + 0.01 * block_height
# Block is aligned so the long direction (block_length) extends along Y, centered at the top
block = cq.Workplane('XY').box(block_width, block_length, block_height).translate((block_x, 0, block_z))
# Combine
result = result.union(block)
result.val().exportStl('MCTS_with_Const.stl')
