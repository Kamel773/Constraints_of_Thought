import cadquery as cq
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
extrude_height = 0.015
# Create the base solid
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Calculate pocket dimensions
pocket_length = base_length - 2 * margin
pocket_width = base_width - margin
# Cut the pocket from the top face, leaving margin on sides and top
# Center pocket so that margin is on both sides and at the top, leaving the 'bottom' bar
pocket_center_y = (margin - base_width) / 2  # Moves pocket downward to leave margin only on top
result = result.faces('>Z').workplane().center(0, pocket_center_y).rect(pocket_length, pocket_width).cutBlind(-base_height)
# Extrude the U-shape upward
result = result.faces('>Z').workplane().rect(pocket_length, pocket_width).extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
