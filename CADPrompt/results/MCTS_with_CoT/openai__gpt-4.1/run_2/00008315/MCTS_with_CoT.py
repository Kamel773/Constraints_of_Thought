import cadquery as cq
result = cq.Workplane("XY").box(0.75, 0.0075, 0.075)
result.val().exportStl("MCTS_with_CoT.stl")