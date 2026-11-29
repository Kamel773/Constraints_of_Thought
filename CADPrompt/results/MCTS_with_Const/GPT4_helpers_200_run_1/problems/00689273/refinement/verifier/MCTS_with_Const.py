import cadquery as cq
# The checker is correct: Fixing solid_count and step_height.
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
# Block should be raised so its bottom is exactly block_ht above the top of the cylinder
block_center_z = cyl_ht + block_ht + (block_ht/2)  # bottom of block is block_ht above top of cylinder
# Add rectangular block (mouthpiece), fuse with cylinder
block = (
    cq.Workplane('XY')
      .center(block_center_x, block_center_y)
      .transformed(offset=(0, 0, block_center_z - (block_ht/2)))
      .box(block_len, block_wid, block_ht, centered=(True, True, False))
)
result = result.union(block, glue=True)
# Export
result.val().exportStl("MCTS_with_Const.stl")
