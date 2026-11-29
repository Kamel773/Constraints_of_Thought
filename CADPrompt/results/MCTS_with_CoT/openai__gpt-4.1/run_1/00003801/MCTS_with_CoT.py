import cadquery as cq
cylinder = cq.Workplane("XY").circle(1.5 / 2).extrude(0.09494)
result = cylinder.faces("<Z").workplane().hole(0.93038, 0.09494)
result.val().exportStl("MCTS_with_CoT.stl")