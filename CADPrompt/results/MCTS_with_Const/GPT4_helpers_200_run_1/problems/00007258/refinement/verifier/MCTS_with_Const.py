import cadquery as cq
length = 0.19091
width = 0.01705
height = 0.75
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))
result.val().exportStl("MCTS_with_Const.stl")