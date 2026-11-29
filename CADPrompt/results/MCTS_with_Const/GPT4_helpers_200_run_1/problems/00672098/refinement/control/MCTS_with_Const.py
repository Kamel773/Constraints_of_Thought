import cadquery as cq
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
extrude_height = 0.01
# Create base box
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Dimensions of cutout
cutout_length = base_length - 2 * margin
cutout_width = base_width - margin
# Cutout starts margin from left/right and from top (Y+): so its center is at (0, -(margin/2))
result = result.faces('>Z').workplane().center(0, -margin/2).rect(cutout_length, cutout_width, centered=True).cutBlind(-base_height)
# Extrude the U-shape by extrude_height upwards
result = result.faces('>Z').workplane().rect(base_length, base_width, centered=True).extrude(extrude_height)
result.val().exportStl('MCTS_with_Const.stl')
