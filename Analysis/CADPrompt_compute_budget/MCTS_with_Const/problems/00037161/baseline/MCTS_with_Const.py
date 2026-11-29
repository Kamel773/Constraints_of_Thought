import cadquery as cq
# Create the solid square base
result = cq.Workplane("XY").box(1.5, 1.5, 0.0255)
# Cut a centered rectangular hole through the entire height
result = result.faces("+Z").workplane().center(0, 0).rect(0.12, 0.24).cutBlind(-0.0255)
# Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")