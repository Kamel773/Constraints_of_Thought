import cadquery as cq
result = cq.Workplane("XY").cylinder(height=1.5, radius=0.014425)
result.val().exportStl("MCTS_with_Const.stl")