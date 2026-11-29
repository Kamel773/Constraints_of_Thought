import cadquery as cq
# Create the base solid: 1.5 x 1.5 x 0.0255 units
result = cq.Workplane("XY").box(1.5, 1.5, 0.0255)
# Cut a centered rectangular hole: 0.12 x 0.24 x 0.0255 units
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").rect(0.12, 0.24).cutBlind(-0.0255)
# Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")