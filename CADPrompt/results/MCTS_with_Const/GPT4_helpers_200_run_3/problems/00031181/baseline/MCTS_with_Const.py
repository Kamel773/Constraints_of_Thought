import cadquery as cq
length = 0.61135
width = 0.36026
height = 0.33843
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))
pass
pass
result.val().exportStl('MCTS_with_Const.stl')
