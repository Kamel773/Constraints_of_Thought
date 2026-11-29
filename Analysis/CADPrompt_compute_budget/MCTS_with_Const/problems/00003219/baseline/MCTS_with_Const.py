import cadquery as cq
result = cq.Workplane("XY").cylinder(height=1.23718, radius=0.27226)
result.val().exportStl("MCTS_with_Const.stl")