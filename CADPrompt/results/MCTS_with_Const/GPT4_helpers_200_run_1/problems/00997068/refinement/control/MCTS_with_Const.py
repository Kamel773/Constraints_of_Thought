import cadquery as cq
length = 0.00875
width = 0.74801
height = 0.03125
cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_left = 0.01875
result = cq.Workplane('XY').box(length, width, height)
base_left = -length / 2
base_bottom = -width / 2
cutout_center_x = base_left + cutout_offset_left + cutout_width / 2
cutout_center_y = base_bottom + cutout_height / 2
result = result.faces('>Z').workplane(origin=(0,0)).transformed(offset=(cutout_center_x, cutout_center_y, 0)).rect(cutout_width, cutout_height).cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")