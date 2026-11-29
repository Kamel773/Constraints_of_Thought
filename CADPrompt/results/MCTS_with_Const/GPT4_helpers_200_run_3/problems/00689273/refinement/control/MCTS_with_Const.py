import cadquery as cq
cyl_diameter = 0.651607
cyl_width = 0.325804
block_length = 0.839006
block_width = 0.201998
block_height = 0.065161
# Create base cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_width)
# Block positioning
block_x = cyl_diameter / 2 + block_length / 2 - 0.02 * block_length
block_y = 0
# The block must be 0.065161 units above the top of the cylinder
block_z = cyl_width + block_height / 2 + 0.065161
block = cq.Workplane('XY').center(block_x, block_y).transformed(offset=(0, 0, block_z)).box(block_length, block_width, block_height, centered=(True, True, True))
# Fuse using .union() with .clean() to ensure single solid
result = result.union(block).combine()
result.val().exportStl('MCTS_with_Const.stl')
