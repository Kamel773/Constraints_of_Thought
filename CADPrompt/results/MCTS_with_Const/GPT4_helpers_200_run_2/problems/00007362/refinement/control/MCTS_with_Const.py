import cadquery as cq
result = cq.Workplane("XY").box(0.75, 0.06429, 0.03929, centered=(True, True, True))
result.val().exportStl("MCTS_with_Const.stl")