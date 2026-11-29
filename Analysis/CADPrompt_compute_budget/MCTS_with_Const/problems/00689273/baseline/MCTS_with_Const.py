import cadquery as cq
# Base cylinder parameters
cyl_dia = 0.651607
cyl_height = 0.325804
# Rectangular block parameters
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006
# Create the base cylinder
result = cq.Workplane('XY').circle(cyl_dia/2).extrude(cyl_height)
# Compute block position: center on X, Y, and slightly above cylinder top (raise by small margin, e.g., 0.01*block_height)
z_margin = 0.01 * block_height
block_z = cyl_height + z_margin + block_height/2
# Place block so its width is along X, length extrudes along Y, and it is centered over cylinder
result = result.union(
    cq.Workplane('XY')
    .center(0,0)
    .transformed(offset=(0,0,block_z))
    .box(block_width, block_length, block_height, combine=False)
)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")