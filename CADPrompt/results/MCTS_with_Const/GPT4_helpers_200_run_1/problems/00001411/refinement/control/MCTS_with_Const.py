import cadquery as cq
result = cq.Workplane("XY").cylinder(1.5, 0.014425)
result.val().exportStl("MCTS_with_Const.stl")