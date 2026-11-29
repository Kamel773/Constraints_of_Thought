import cadquery as cq
cylinder = cq.Workplane("XY").circle(1.31858 / 2).extrude(0.468766)
prism = cq.Workplane("XY").box(1.5, 0.1875, 0.075)
prism_z = 0.468766 + 0.075 / 2
prism = prism.translate((0, 0, prism_z))
result = cylinder.union(prism)
result.val().exportStl("MCTS_with_Const.stl")