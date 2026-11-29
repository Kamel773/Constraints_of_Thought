import cadquery as cq
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
extrude_height = 0.01
result = cq.Workplane('XY').box(base_length, base_width, base_height)
cutout_length = base_length - 2 * margin
cutout_width = base_width - margin
result = result.faces('>Z').workplane().center(0, -(margin/2)).rect(cutout_length, cutout_width, centered=True).cutBlind(-base_height)
result = result.faces('>Z').workplane().tag('top').rect(base_length, base_width).extrude(extrude_height)
result.val().exportStl('MCTS_with_Const.stl')