import cadquery as cq
length = 0.02812
width = 0.02812
height = 0.75
# The request is for a square, so use .box instead of .rect to ensure a prismatic solid with clear top and bottom faces
result = cq.Workplane('XY').box(length, width, height)
result.val().exportStl("MCTS_with_Const.stl")