import cadquery as cq
result = cq.Workplane("XY").box(0.59437, 0.44577, 0.37148)
result.val().exportStl("MCTS_with_Const.stl")