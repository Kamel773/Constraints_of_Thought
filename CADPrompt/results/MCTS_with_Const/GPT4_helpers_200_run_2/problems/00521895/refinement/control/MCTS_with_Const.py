import cadquery as cq
base = cq.Workplane("XY").box(1, 0.75, 0.75)
cylinder = cq.Workplane("XY").center(0, 0).circle(0.25).circle(0.2).extrude(0.75)
result = base.cut(cylinder)
result.val().exportStl("MCTS_with_Const.stl")