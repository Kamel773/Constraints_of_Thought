import cadquery as cq
# Create the base block: 0.75 (length, X) x 0.5 (width, Y) x 0.75 (height, Z)
result = cq.Workplane('XY').box(0.75, 0.5, 0.75)
# On the top face, cut a central rectangle: 0.25 (length, X) x 0.5 (width, Y), cut down 0.25 units
result = result.faces('>Z').workplane().center(0, 0).rect(0.25, 0.5).cutBlind(-0.25)
result.val().exportStl("MCTS_with_Const.stl")