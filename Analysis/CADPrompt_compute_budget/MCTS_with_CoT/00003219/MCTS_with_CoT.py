import cadquery as cq
result = cq.Workplane("XY").circle(0.27226).extrude(1.23718)
result.val().exportStl("MCTS_with_CoT.stl")