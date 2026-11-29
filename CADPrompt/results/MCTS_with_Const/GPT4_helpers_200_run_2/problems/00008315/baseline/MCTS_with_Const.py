import cadquery as cq
result = cq.Workplane('XY').box(0.75, 0.0075, 0.075, centered=(True, True, True))
pass
result.val().exportStl('MCTS_with_Const.stl')
