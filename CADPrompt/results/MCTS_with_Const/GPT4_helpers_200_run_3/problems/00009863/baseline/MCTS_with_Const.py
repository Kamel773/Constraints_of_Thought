import cadquery as cq
length = 1.5
width = 0.83721
height = 0.07849
result = cq.Workplane('XY').center(0, 0).box(length, width, height, centered=(True, True, False))
result.val().exportStl("MCTS_with_Const.stl")