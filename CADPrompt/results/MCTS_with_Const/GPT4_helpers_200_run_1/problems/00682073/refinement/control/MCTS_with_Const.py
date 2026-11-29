import cadquery as cq
# Create the base block: 0.75 (X) x 0.5 (Y) x 0.75 (Z)
result = cq.Workplane('XY').box(0.75, 0.5, 0.75)
# On the top face (Z+), position the cutout rectangle: 0.25 (X) x 0.5 (Y), aligned with the top edge (X+)
# The center of the cutout should be at X = (0.75/2 - 0.25/2) = 0.25, Y = 0
result = result.faces('>Z').workplane().center(0.25, 0).rect(0.25, 0.5).cutBlind(-0.25)
result.val().exportStl("MCTS_with_Const.stl")