import cadquery as cq
result = cq.Workplane("XY").rect(0.02812, 0.02812, forConstruction=False).extrude(0.75)
result.val().exportStl("MCTS_with_Const.stl")