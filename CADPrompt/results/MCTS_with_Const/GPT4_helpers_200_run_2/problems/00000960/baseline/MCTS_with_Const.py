import cadquery as cq
# Base rectangle dimensions
base_length = 0.75
base_width = 0.75
base_height = 0.00195
# Second rectangle dimensions
rect2_length = 0.281257
rect2_width = 0.0625
rect2_height = base_height
# Create base
base = cq.Workplane('XY').box(base_length, base_width, base_height)
# Calculate translation for the second rectangle
# Position so its left face is flush with right face of base, bottom edge halfway up base height
# The base's center is at (0,0,0), so right face X = +base_length/2
# The second rectangle's center x = +base_length/2 + rect2_length/2
rect2_center_x = base_length/2 + rect2_length/2
# The base's top face is at Z = +base_height/2, bottom at -base_height/2
# Want bottom of rect2 at Z = 0 (halfway up base height)
# So rect2's center Z = rect2_height/2
rect2_center_z = rect2_height/2
# For Y, align rect2 so it doesn't extend above base top face: let's put it at center Y = 0
rect2_center_y = 0
rect2 = cq.Workplane('XY').transformed(offset=(rect2_center_x, rect2_center_y, rect2_center_z)).box(rect2_length, rect2_width, rect2_height)
# Fuse (union)
result = base.union(rect2)
# Export
result.val().exportStl("MCTS_with_Const.stl")