import cadquery as cq
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
extrude_height = 0.015
result = cq.Workplane('XY').box(base_length, base_width, base_height)
pocket_length = base_length - 2 * margin
pocket_width = base_width - margin
# Cut the pocket from the top face
result = result.faces('>Z').workplane().center(0, -margin/2).rect(pocket_length, pocket_width).cutBlind(-base_height)
# After pocket, make a rectangle again and extrude upward
result = result.faces('>Z').workplane().rect(pocket_length, pocket_width).extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")