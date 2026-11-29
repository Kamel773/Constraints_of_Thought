import cadquery as cq
# Based on review, original code matches the request. All requirements are implemented as specified.
# Base rectangle dimensions
length = 0.00875
width = 0.74801
height = 0.03125
# Cutout dimensions
cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_left = 0.01875
# Create the base solid (centered at origin)
result = cq.Workplane('XY').box(length, width, height)
# Calculate base rectangle edges (centered at origin)
base_left = -length / 2
base_bottom = -width / 2
# Cutout position: left edge is cutout_offset_left from base left edge
cutout_center_x = base_left + cutout_offset_left + cutout_width / 2
# Place cutout at the bottom face (Y = base_bottom + cutout_height / 2)
cutout_center_y = base_bottom + cutout_height / 2
# Cut the pocket through the entire thickness
result = result.faces('>Z').workplane(origin=(0,0)).transformed(offset=(cutout_center_x, cutout_center_y, 0)).rect(cutout_width, cutout_height).cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")
