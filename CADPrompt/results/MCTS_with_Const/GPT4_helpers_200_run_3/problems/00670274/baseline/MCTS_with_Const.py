import cadquery as cq
# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822
cutout_depth = height
# Create main rectangle solid
result = cq.Workplane('XY').box(length, width, height)
# Calculate corner positions
x_half = length / 2
y_half = width / 2
cutout_offset_x = x_half - cutout_size / 2
cutout_offset_y = y_half - cutout_size / 2
# Positions for the four corners
corner_positions = [
    ( cutout_offset_x,  cutout_offset_y),
    (-cutout_offset_x,  cutout_offset_y),
    (-cutout_offset_x, -cutout_offset_y),
    ( cutout_offset_x, -cutout_offset_y)
]
# Cut out the four squares
for (x, y) in corner_positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x, y, 0)).rect(cutout_size, cutout_size).cutBlind(-cutout_depth)
result.val().exportStl("MCTS_with_Const.stl")