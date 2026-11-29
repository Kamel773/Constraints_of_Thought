import cadquery as cq
length = 0.75
width = 0.0075
height = 0.075
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))
result.val().exportStl("MCTS_with_Const.stl")