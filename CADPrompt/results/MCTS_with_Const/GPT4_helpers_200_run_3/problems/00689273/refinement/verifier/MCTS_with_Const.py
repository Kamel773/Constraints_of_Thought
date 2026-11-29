import cadquery as cq
cyl_diameter = 0.651607
cyl_width = 0.325804
block_length = 0.839006
block_width = 0.201998
block_height = 0.065161
cyl = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_width)
block_x = (cyl_diameter / 2) + (block_length / 2) - 0.02 * block_length
block_y = 0
block_z = cyl_width + (block_height / 2) + 0.01 * block_height
block = cq.Workplane('XY').center(block_x, block_y).transformed(offset=(0, 0, block_z)).box(block_length, block_width, block_height, centered=(True, True, True))
result = cyl.union(block)
result.val().exportStl('MCTS_with_Const.stl')