import cadquery as cq
cyl_diam = 0.651607
cyl_height = 0.325804
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006
result = cq.Workplane('XY').circle(cyl_diam / 2).extrude(cyl_height)
block_z = cyl_height / 2 + block_height / 2 + 0.01 * block_height
block = cq.Workplane('XY').box(block_width, block_length, block_height).translate((0, 0, block_z))
result = result.union(block)
pass
result.val().exportStl('MCTS_with_Const.stl')
