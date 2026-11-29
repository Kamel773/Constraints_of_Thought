import cadquery as cq
result = cq.Workplane("XY").rect(0.59437, 0.44577).extrude(0.37148)
result.val().exportStl("MCTS_with_CoT.stl")