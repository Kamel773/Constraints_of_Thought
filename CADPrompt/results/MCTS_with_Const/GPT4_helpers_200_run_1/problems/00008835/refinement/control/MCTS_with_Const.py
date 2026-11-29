import cadquery as cq
length = 0.02812
width = 0.02812
height = 0.75
result = cq.Workplane('XY').rect(length, width).extrude(height)
result.val().exportStl("MCTS_with_Const.stl")