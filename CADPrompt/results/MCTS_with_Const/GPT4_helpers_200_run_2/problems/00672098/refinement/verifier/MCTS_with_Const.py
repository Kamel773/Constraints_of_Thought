import cadquery as cq
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
extrude_height = 0.015
# Create the main base
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Calculate the cutout dimensions (centered, margin on both sides and top)
pocket_length = base_length - 2 * margin
pocket_width = base_width - margin
# The cutout is positioned so that there is margin on both sides and at the top (positive Y), open at the bottom (negative Y)
# So the cutout rectangle should be shifted toward +Y by (margin/2)
# Center of base is at (0, 0), so cutout center is at (0, (margin/2))
result = result.faces('>Z').workplane().center(0, margin/2).rect(pocket_length, pocket_width).cutBlind(-base_height)
# Extrude the remaining top face by extrude_height to give the U-shape thickness
result = result.faces('>Z').workplane().rect(base_length, base_width).extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")
