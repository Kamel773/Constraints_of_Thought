import cadquery as cq
# Dimensions
length = 0.00875
width = 0.74801
height = 0.03125
cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_x = 0.01875
# Create base solid
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Cutout position: XY plane at bottom face
cutout_center_x = -length/2 + cutout_offset_x + cutout_width/2
cutout_center_y = 0
result = result.faces('>Z').workplane(origin=(0,0,-height/2)).center(cutout_center_x, cutout_center_y).rect(cutout_width, cutout_height).cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")