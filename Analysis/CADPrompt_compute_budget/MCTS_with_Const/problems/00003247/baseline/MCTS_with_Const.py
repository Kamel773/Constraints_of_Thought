import cadquery as cq
result = cq.Workplane("XY").box(0.3, 0.7, 0.3)
result.val().exportStl("MCTS_with_Const.stl")