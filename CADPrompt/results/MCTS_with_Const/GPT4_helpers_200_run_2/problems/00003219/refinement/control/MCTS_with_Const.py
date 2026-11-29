import cadquery as cq
result = cq.Workplane("XY").cylinder(1.23718, 0.27226)
result.val().exportStl("MCTS_with_Const.stl")