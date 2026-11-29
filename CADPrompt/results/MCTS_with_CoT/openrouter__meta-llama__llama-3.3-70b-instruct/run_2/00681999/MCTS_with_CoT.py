import cadquery as cq
result = (cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25).cut(cq.Workplane("XY").rect(0.25, 0.25).translate((0.75/2 - 0.25/2, 0.5/2 - 0.25/2, 0)).extrude(0.25)))
result.val().exportStl("MCTS_with_CoT.stl")