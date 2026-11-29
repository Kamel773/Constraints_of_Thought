import cadquery as cq
# Dimensions
cyl_diam = 0.651607
cyl_height = 0.325804
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006
# Create cylinder
result = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height)
# Position block: center X, Y; bottom of block just touching top of cylinder (slightly raised for a margin)
# The block should be centered along X, and along Y, and extrude along Y
# The block's Y (length) is along the cylinder's diameter direction, so center at Y=0
# The block's Z bottom is at cyl_height + margin
margin = 0.01 * block_height
block_z = cyl_height + (block_height / 2) + margin
block = cq.Workplane('XY').box(block_width, block_length, block_height).translate((0, 0, block_z))
# Union block to cylinder
result = result.union(block)
result.val().exportStl('MCTS_with_Const.stl')
