import cadquery as cq
leg = 0.375
outer = cq.Workplane("XY").rect(0.75, 0.75).extrude(0.1875)
cutout = cq.Workplane("XY").moveTo((0.75 - leg) / 2, (0.75 - leg) / 2).rect(0.75 - leg, 0.75 - leg).extrude(0.1875)
result = outer.cut(cutout)
result.val().exportStl("MCTS_with_Const.stl")