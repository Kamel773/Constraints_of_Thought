import cadquery as cq
# Dimensions
cyl_dia = 0.651607
cyl_ht = 0.325804
block_len = 0.839006
block_wid = 0.201998
block_ht = 0.065161
# Create main cylinder
result = cq.Workplane('XY').circle(cyl_dia/2).extrude(cyl_ht)
# Calculate block positioning
block_center_y = 0  # center on Y
block_center_x = (cyl_dia/2) + (block_len/2)  # flush with cylinder surface, extends outwards
block_center_z = cyl_ht + (block_ht/2) * 0.6  # slightly raised above top (0.1 * block_ht above top)
# Add rectangular block (mouthpiece)
result = result.union(
    cq.Workplane('XY')
      .center(block_center_x, block_center_y)
      .transformed(offset=(0, 0, block_center_z - (block_ht/2)))
      .box(block_len, block_wid, block_ht, centered=(True, True, False))
)
# Export
result.val().exportStl("MCTS_with_Const.stl")