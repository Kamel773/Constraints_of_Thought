import cadquery as cq
result = cq.Workplane("XY").center(0.125, 0.125).rect(0.25, 0.25).extrude(0.5)
result.val().exportStl("MCTS_with_Const.stl")