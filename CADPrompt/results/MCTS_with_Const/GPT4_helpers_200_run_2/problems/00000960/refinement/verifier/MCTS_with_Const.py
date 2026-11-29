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
# The base's center is at (0,0,0), so right face X = +base_length/2
# Place rect2 so its left face is flush with right edge of base
rect2_center_x = base_length/2 + rect2_length/2
# The base's center is at Z=0, top is +base_height/2
# To start rect2 halfway up base height: bottom of rect2 at Z=0
# So center of rect2 is at Z = rect2_height/2
rect2_center_z = rect2_height/2
# Y center: align to base (centered)
rect2_center_y = 0
# Create rect2 and union
rect2 = cq.Workplane('XY').transformed(offset=(rect2_center_x, rect2_center_y, rect2_center_z)).box(rect2_length, rect2_width, rect2_height)
result = base.union(rect2)
result.val().exportStl("MCTS_with_Const.stl")
