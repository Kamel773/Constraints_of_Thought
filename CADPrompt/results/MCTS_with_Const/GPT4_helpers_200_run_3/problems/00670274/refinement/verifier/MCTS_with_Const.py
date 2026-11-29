import cadquery as cq
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822
cutout_depth = height
result = cq.Workplane('XY').box(length, width, height)
x_half = length / 2
y_half = width / 2
cutout_offset_x = x_half - cutout_size / 2
cutout_offset_y = y_half - cutout_size / 2
corner_positions = [
    ( cutout_offset_x,  cutout_offset_y),
    (-cutout_offset_x,  cutout_offset_y),
    (-cutout_offset_x, -cutout_offset_y),
    ( cutout_offset_x, -cutout_offset_y)
]
for (x, y) in corner_positions:
    result = result.faces('>Z').workplane(origin=(x, y, height/2)).rect(cutout_size, cutout_size).cutBlind(-cutout_depth)
result.val().exportStl("MCTS_with_Const.stl")