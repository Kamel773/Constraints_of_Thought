import cadquery as cq
result = cq.Workplane("XY").rect(0.75, 0.42).extrude(0.015)
result.val().exportStl("MCTS_with_Const.stl")