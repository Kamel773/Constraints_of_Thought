import cadquery as cq

length = 0.00875
width = 0.74801
height = 0.03125

cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_left = 0.01875
cutout_offset_bottom = 0.0

result = cq.Workplane('XY').rect(length, width).extrude(height)

cutout_center_x = -length/2 + cutout_offset_left + cutout_width/2
cutout_center_y = -width/2 + cutout_height/2

result = result.faces('>Z').workplane(offset=-height).center(cutout_center_x, cutout_center_y).rect(cutout_width, cutout_height).cutBlind(-height)

result.val().exportStl("MCTS_with_CoT.stl")