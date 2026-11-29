import cadquery as cq
result = cq.Workplane("XY").box(1.5, 1.5, 0.75)
result.val().exportStl("MCTS_with_Const.stl")