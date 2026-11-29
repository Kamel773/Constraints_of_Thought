import cadquery as cq
cylinder = cq.Workplane("XY").circle(1.31858/2).extrude(0.468766)
top_prism = cq.Workplane("XY").box(1.5, 0.1875, 0.075)
top_prism = top_prism.translate((0, 0, 0.468766 + 0.075/2))
result = cylinder.union(top_prism)
result.val().exportStl("MCTS_with_Const.stl")