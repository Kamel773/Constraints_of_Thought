import cadquery as cq
length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816
extrude_amount = 0.01
base = cq.Workplane('XY').box(length, width, height)
pocket_length = length - 2 * margin
pocket_width = width - margin
pocket_height = height + 1e-3
# Cut the pocket to form the U shape: centered, shifted toward the bottom so top and sides have margin
result = base.faces('>Z').workplane(centerOption='CenterOfBoundBox').transformed(offset=(0, -(margin/2), 0)).rect(pocket_length, pocket_width).cutBlind(-pocket_height)
# Extrude the U shape upwards by extrude_amount
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(length, width).extrude(extrude_amount)
result.val().exportStl("MCTS_with_Const.stl")