import cadquery as cq
result = cq.Workplane("XY").rect(0.66788, 0.75, centered=True).extrude(0.32847)
result.val().exportStl("MCTS_with_Const.stl")