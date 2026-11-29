import cadquery as cq
# Create the base rectangular block
result = cq.Workplane('XY').box(0.75, 0.5, 0.75)
# Cut the centered rectangle from the top face to form the 'U' shape
result = result.faces('>Z').workplane().center(0, 0).rect(0.25, 0.5).cutBlind(-0.25)
# Export the result as STL
result.val().exportStl("MCTS_with_Const.stl")