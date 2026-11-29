import cadquery as cq
result = cq.Workplane("XY").box(0.75, 0.06429, 0.03929)
result.val().exportStl("MCTS_with_CoT.stl")