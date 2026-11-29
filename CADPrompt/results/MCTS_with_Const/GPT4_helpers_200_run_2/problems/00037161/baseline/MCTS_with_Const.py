import cadquery as cq
# Create the main square block
result = cq.Workplane("XY").box(1.5, 1.5, 0.0255)
# Cut the central rectangle hole
result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(0.12, 0.24).cutBlind(-0.0255)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")